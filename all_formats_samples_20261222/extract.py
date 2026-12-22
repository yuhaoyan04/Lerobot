"""Inspect real local records; export bounded, explicitly labeled Markdown previews."""
from __future__ import annotations
import argparse
import csv
import hashlib
import io
import json
import math
import os
import re
import tarfile
from collections import Counter
from pathlib import Path

import av
import h5py
import hdf5plugin  # Registers the upstream HDF5 compression filters.
import lance
import numpy as np
import pyarrow as pa
import pyarrow.parquet as pq
from PIL import Image

OUT = Path(__file__).resolve().parent
ROOT = Path(os.environ.get("WM_DATA_DIR", "/opt/huawei/explorer-env/dataset/ag_data/data"))
PRUNE = {".git", ".cache", "checkpoints", "ckpt", "hf_cache", "videos", "images", "depth", "captures", "compressed_images", "reference", "fig", "figures"}


def walk(root, depth=6):
    if not root.exists():
        return
    queue = [(root, 0)]
    while queue:
        p, level = queue.pop(0)
        for child in sorted(p.iterdir()):
            if child.name.startswith(".") or child.is_symlink():
                continue
            if child.is_dir():
                if child.suffix == ".lance":
                    yield child
                elif level < depth and child.name not in PRUNE:
                    queue.append((child, level + 1))
            elif child.is_file():
                yield child


def first(root, suffix, reject=()):
    return next((p for p in walk(root) if p.suffix == suffix and not any(x in p.name for x in reject)), None)


def line(path, index=0):
    with path.open(encoding="utf-8") as f:
        for i, s in enumerate(f):
            if i == index:
                return json.loads(s)
    raise ValueError("source_row_missing")


def parquet(path, index=0):
    p = pq.ParquetFile(path)
    count = min(index + 1, p.metadata.num_rows)
    batch = next(p.iter_batches(batch_size=count))
    return batch.slice(count - 1, 1).to_pylist()[0], str(p.schema_arrow)


def arrow(path):
    stream = pa.memory_map(str(path))
    try:
        reader = pa.ipc.open_stream(stream)
        batch = next(iter(reader))
    except pa.ArrowInvalid:
        stream.seek(0)
        reader = pa.ipc.open_file(stream)
        batch = reader.get_batch(0)
    return batch.slice(0, 1).to_pylist()[0], str(reader.schema)


class Sample:
    def __init__(self, spec):
        self.spec = spec
        self.images = []
        self.notes = []
        self.assets = {}
        self.source = None
        self.locator = "row=0"
        self.schema = ""

    def image(self, data, label):
        raw = data
        if isinstance(data, np.ndarray):
            buf = io.BytesIO()
            Image.fromarray(data).save(buf, format="PNG")
            data = buf.getvalue()
        try:
            with Image.open(io.BytesIO(data)) as im:
                im.verify()
            with Image.open(io.BytesIO(data)) as im:
                fmt, size = im.format.lower(), list(im.size)
            suffix = {"jpeg": ".jpg", "png": ".png", "webp": ".webp"}.get(fmt)
            if not suffix:
                return None
        except (OSError, ValueError, SyntaxError):
            return None
        sha = hashlib.sha256(data).hexdigest()
        name = "assets/" + sha + suffix
        target = OUT / name
        if not target.exists():
            target.write_bytes(data)
        self.assets[name] = sha
        item = {"asset_ref": name, "sha256": sha, "size_wh": size, "label": label}
        if len(self.images) < 6 and name not in [x["asset_ref"] for x in self.images]:
            self.images.append(item)
        return item

    def pack(self, value, label="row", depth=0):
        if isinstance(value, bytes):
            item = self.image(value, label) if len(self.images) < 6 else None
            return item or {"binary_bytes": len(value), "sha256": hashlib.sha256(value).hexdigest(), "not_exported": True}
        if isinstance(value, np.ndarray):
            if value.dtype == np.uint8 and value.ndim == 3 and value.shape[-1] in (3, 4):
                return self.image(value, label)
            return {"shape": list(value.shape), "dtype": str(value.dtype), "values": self.pack(value.tolist(), label, depth + 1)}
        if isinstance(value, np.generic):
            return self.pack(value.item(), label, depth)
        if isinstance(value, dict):
            return {str(k): self.pack(v, label + "." + str(k), depth + 1) for k, v in value.items()}
        if isinstance(value, (list, tuple)):
            limit = 16 if depth < 2 else 12
            if len(value) > limit:
                return {"source_count": len(value), "preview": [self.pack(v, label + f"[{i}]", depth + 1) for i, v in enumerate(value[:limit])], "truncated": True}
            return [self.pack(v, label + f"[{i}]", depth + 1) for i, v in enumerate(value)]
        if isinstance(value, str) and len(value) > 18000:
            return {"source_chars": len(value), "preview": value[:18000], "truncated": True}
        if isinstance(value, float) and not math.isfinite(value):
            return {"nonfinite_source_value": str(value)}
        if value is None or isinstance(value, (str, int, float, bool)):
            return value
        return str(value)

    def video(self, path, timestamp, label):
        with av.open(str(path)) as container:
            stream = container.streams.video[0]
            container.seek(max(0, int(timestamp / stream.time_base) - 1), stream=stream, backward=True)
            best, residual = None, float("inf")
            for frame in container.decode(stream):
                if frame.pts is None:
                    continue
                pts = float(frame.pts * stream.time_base)
                if abs(pts - timestamp) < residual:
                    best, residual = frame, abs(pts - timestamp)
                if pts > timestamp:
                    break
            if best is None:
                raise ValueError("no_decoded_video_frame")
            buf = io.BytesIO()
            best.to_image().save(buf, format="PNG")
            item = self.image(buf.getvalue(), label)
            item.update(video_source=str(path.relative_to(ROOT)), requested_time_s=timestamp,
                        actual_pts_s=float(best.pts * stream.time_base), residual_s=residual)

    def paths(self, value, root):
        requested = []
        embedded_paths = set()
        def embedded(v):
            if isinstance(v, dict):
                if isinstance(v.get("bytes"), bytes) and v["bytes"]:
                    if isinstance(v.get("path"), str): embedded_paths.add(v["path"])
                    return
                for x in v.values(): embedded(x)
            elif isinstance(v, list):
                for x in v: embedded(x)
        embedded(value)
        def collect(v):
            if isinstance(v, dict):
                if isinstance(v.get("bytes"), bytes) and v["bytes"]:
                    return  # The path in an embedded-image struct is an identifier.
                for k, x in v.items():
                    if k in {"images", "image", "input_images", "image_path", "image_paths", "image_path_mapping", "frames", "path"} or k.startswith("image"):
                        collect(x)
                    elif isinstance(x, (dict, list)):
                        collect(x)
            elif isinstance(v, list):
                for x in v[:48]: collect(x)
            elif isinstance(v, str) and len(v) < 1000 and re.search(r"\.(png|jpe?g|webp)$", v, re.I):
                if v not in requested: requested.append(v)
        collect(value)
        requested = [name for name in requested if name not in embedded_paths][:6]
        missing = []
        for name in requested:
            candidates = [root / name, root.parent / name, ROOT / name]
            p = next((p for p in candidates if p.is_file() and p.resolve().is_relative_to(ROOT.resolve())), None)
            if p:
                self.image(p.read_bytes(), name)
            else:
                missing.append(name)
        archives = list(root.glob("*.tar")) + sorted((root / "images_shards").glob("*.tar"))
        for archive in archives:
            if not missing: break
            with tarfile.open(archive, "r:") as tf:
                for member in tf:
                    key = member.name.removeprefix("./")
                    if key in missing and member.isfile() and member.size <= 16 * 1024 * 1024:
                        data = tf.extractfile(member).read()
                        self.image(data, f"{archive.name}:{key}")
                        missing.remove(key)
                    if not missing: break
        if missing:
            self.notes.append({"unresolved_source_image_refs": missing, "status": "media_missing_in_local_source"})

    def load(self):
        p = ROOT / self.spec["path"]
        kind = self.spec["reader"]
        if kind == "empty":
            self.source = p
            return {"directory": str(p.relative_to(ROOT)), "children": [x.name for x in p.iterdir()], "status": "no_payload_found"}
        if kind == "metadata":
            self.source = p
            return {"metadata": json.loads(p.read_text()), "not_a_training_sample": True}
        if kind == "lerobot":
            info = json.loads((p / "meta/info.json").read_text())
            source = first(p / "data", ".parquet")
            self.source = source
            row, self.schema = parquet(source, 30)
            self.locator = "row=min(30, num_rows-1); frame_index=" + str(row["frame_index"])
            taskfile = first(p / "meta", ".parquet", ("episode",))
            task = None
            if taskfile:
                try:
                    table = pq.read_table(taskfile)
                    ix = row.get("task_index", 0)
                    matches = [r for r in table.to_pylist() if r.get("task_index", r.get("__index_level_0__")) == ix]
                    task = matches[0] if matches else table.slice(0, 1).to_pylist()[0]
                except (ValueError, KeyError): pass
            videos = [k for k, v in info["features"].items() if v.get("dtype") == "video"]
            meta = None
            if videos and (p / "meta/episodes").is_dir():
                cols = ["episode_index"] + ["videos/"+k+"/"+suffix for k in videos for suffix in ("chunk_index","file_index","from_timestamp")]
                meta = pq.read_table(p / "meta/episodes", columns=cols, filters=[("episode_index", "=", row["episode_index"])]).to_pylist()[0]
            for view in videos[:4]:
                prefix = "videos/" + view + "/"
                values = {"video_key": view, "chunk_index": meta[prefix+"chunk_index"] if meta else row["episode_index"]//info.get("chunks_size", 1000),
                          "file_index": meta[prefix+"file_index"] if meta else 0, "episode_index": row["episode_index"], "episode_chunk": row["episode_index"]//info.get("chunks_size", 1000)}
                video = p / info["video_path"].format(**values)
                try:
                    self.video(video, float(row.get("timestamp", 0)) + (meta[prefix+"from_timestamp"] if meta else 0), view)
                except Exception as e:
                    self.notes.append({"video": str(video), "decode_error": str(e)})
            return {"data_row": row, "task_metadata": task, "fps": info.get("fps"), "robot_type": info.get("robot_type"), "features": info["features"]}
        if kind == "lance":
            self.source = p
            ds = lance.dataset(str(p))
            self.schema = str(ds.schema)
            return ds.take([0]).to_pylist()[0]
        if kind == "context":
            candidates = {}
            with (p / "manifest.jsonl").open() as f:
                for raw in f:
                    r = json.loads(raw)
                    name = r["path"]
                    if ".lance/" in name and r.get("role") == "dataset_payload":
                        prefix = name.split(".lance/", 1)[0] + ".lance"
                        candidates[prefix] = r
            preferred = self.spec.get("match", "")
            choices = sorted(candidates, key=lambda k: (preferred not in str(candidates[k]), candidates[k].get("split") not in ("training", "train"), k))
            if not choices:
                raise ValueError("no_lance_payload_in_manifest")
            self.source = p / choices[0]
            ds = lance.dataset(str(self.source))
            self.schema = str(ds.schema)
            return {"manifest_payload": candidates[choices[0]], "data_row": ds.take([0]).to_pylist()[0]}
        if kind == "hdf5":
            self.source = p
            result, schema = {}, {}
            with h5py.File(p, "r") as f:
                for key, ds in f.items():
                    if isinstance(ds, h5py.Dataset):
                        schema[key] = {"shape": list(ds.shape), "dtype": str(ds.dtype)}
                        result[key] = ds[0] if ds.shape else ds[()]
            self.schema = json.dumps(schema, indent=2)
            return result
        if kind == "npz":
            self.source = p
            with np.load(p, allow_pickle=False) as f:
                return {k: {"shape": list(f[k].shape), "dtype": str(f[k].dtype), "sample": f[k][:1] if f[k].ndim else f[k]} for k in f.files}
        if kind == "spar_bin":
            self.source = p
            row = line(p)
            frames = []
            for i, group in enumerate(row["images_info"][:3]):
                r = group[0]
                with (p.parent / r["bin_path"]).open("rb") as f:
                    f.seek(r["offset"]); data = f.read(r["length"])
                self.image(data, f"images_info[{i}][0], byte_offset={r['offset']}")
                frames.append(r)
            arrays = {}
            for a in sorted(p.parent.glob("*.npy")):
                arr = np.load(a, mmap_mode="r", allow_pickle=False)
                arrays[a.name] = {"shape": list(arr.shape), "dtype": str(arr.dtype), "first_values": arr[:32].tolist()}
            return {"metadata": row, "selected_frames": frames, "token_and_offset_arrays": arrays}
        if kind == "auto":
            if (p / "meta/info.json").is_file():
                self.spec["reader"] = "lerobot"
                return self.load()
            reject = ("index", "manifest", "candidates", "audit", "reject")
            q = first(p / "train", ".jsonl", reject) or first(p, ".jsonl", reject)
            q = q or first(p, ".arrow") or first(p, ".parquet")
            if not q:
                raise ValueError("no_record_payload_found")
            p = q
            kind = p.suffix[1:]
        self.source = p
        if kind == "parquet":
            row, self.schema = parquet(p)
        elif kind == "arrow":
            row, self.schema = arrow(p)
        elif kind == "json":
            obj = json.loads(p.read_text()); row = obj[0] if isinstance(obj, list) else obj
        elif kind == "csv":
            with p.open(newline="", encoding="utf-8") as stream:
                row = next(csv.DictReader(stream))
        else:
            row = line(p, self.spec.get("row", 0))
            self.locator = "line=" + str(self.spec.get("row", 0) + 1)
        if self.spec.get("json_messages") and isinstance(row.get("messages"), str):
            row["messages"] = json.loads(row["messages"])
        if self.spec.get("root"):
            root = ROOT / self.spec["root"]
        else:
            root = p.parent
        if self.spec.get("spar_refs"):
            root = ROOT / "SPAR-CPT-RoboDesk/shards" / row["shard"]
            for ref in row["images"][:3]:
                with (root / ref["bin_path"]).open("rb") as f:
                    f.seek(ref["offset"]); data = f.read(ref["length"])
                self.image(data, f"{ref['bin_path']}:{ref['offset']}+{ref['length']}")
        if not self.spec.get("quality_block"):
            self.paths(row, root)
        return row


def export(spec):
    sample = Sample(dict(spec))
    error = None
    try:
        raw = sample.load()
        packed = sample.pack(raw)
        status = {"empty": "empty_directory", "metadata": "metadata_only"}.get(spec["reader"], "sampled")
    except Exception as e:
        error = type(e).__name__ + ":" + str(e)
        packed, status = {}, "read_failed"
    if spec.get("quality_block"):
        status = "quality_blocked" if not error else status
        # Do not republish unrelated private work chat while demonstrating schema contamination.
        if isinstance(packed, dict):
            packed = {"id": packed.get("id"), "meta": packed.get("meta"),
                      "field_names": list(packed), "tools": packed.get("tools"),
                      "messages": {"not_exported": True, "reason": "Unrelated project discussion/collaboration logs in robot-labeled source row; not a verified manipulation dialogue"}}
    source = sample.source or ROOT / spec["path"]
    identity = {"path": str(source.relative_to(ROOT)), "locator": sample.locator}
    if source.is_file(): identity.update(bytes=source.stat().st_size, mtime_ns=source.stat().st_mtime_ns)
    record = {"inspection_schema": "source_format_preview_v1", "source": spec["source"],
              "format": spec["format"], "status": status, "training_export_allowed": False,
              "source_identity": identity, "extraction_error": error, "notes": sample.notes,
              "preview_policy": "One real row/first time step. Long strings, lists and arrays explicitly truncated. Media max six views, binary payloads replaced by content hashes. Not a wm_sample_v1 training conversion.",
              "media": sample.images, "row_preview": packed}
    name = spec["id"]
    (OUT / "records" / (name + ".json")).write_text(json.dumps(record, ensure_ascii=False, indent=2, allow_nan=False) + "\n")
    md = ["# " + spec["source"], "[返回全部来源和格式目录](../README.md)",
          f'格式：`{spec["format"]}`；读取状态：`{status}`；训练导出：`false`。',
          "原始数据根目录：`" + str(ROOT) + "`；相对来源与定位：", "```json\n" + json.dumps(identity, ensure_ascii=False, indent=2) + "\n```",
          "这是从本地实际文件读取的一条原始样本或一个时间步的格式检查。尚未自动转成 FAST/SLOW 或通过物理反事实验收。长列表、文本和数组的截断均明确标记。"]
    if spec.get("quality_block"): md.append("**质量阻断：该来源记录混入项目讨论/协作日志，不能当作机器人操作监督。此处只展示字段及定位，未公开无关工作对话。**")
    if sample.images:
        md += ["## 实际媒体", "下图从该条样本的内嵌字节、视频 PTS、帧偏移或明确路径提取；不使用其他样本的图片替代。"]
        for im in sample.images:
            md += ["### " + im["label"].replace("\n", " ")[:180], "![实际媒体](../" + im["asset_ref"] + ")"]
    else: md.append("本条未提取到可展示图像：可能为纯文本/数值格式、空目录，或原样本的图像引用缺失。具体以 notes 和字段为准，不补造图片。")
    if sample.notes or error: md += ["## 读取问题", "```json\n" + json.dumps({"notes": sample.notes, "error": error}, ensure_ascii=False, indent=2) + "\n```"]
    if sample.schema: md += ["## 原生 Schema", "```text\n" + sample.schema + "\n```"]
    md += ["## 实际字段与值", "```json\n" + json.dumps(packed, ensure_ascii=False, indent=2, allow_nan=False) + "\n```",
           f'[本条结构化检查记录](../records/{name}.json)',
           "## 接入统一数据的检查点", spec.get("checks", "需核对任务/角色、监督字段、时间与相机、本体和动作单位。没有可恢复仿真快照、完整对象清单及共同起点执行证据时，不生成或宣称物理反事实。非机器人数据只作为各自任务数据，不伪造机器人状态和动作。")]
    (OUT / "samples" / (name + ".md")).write_text("\n\n".join(md) + "\n")
    result = {k: spec[k] for k in ("id", "source", "format", "path")}
    result.update(status=status, images=len(sample.images), notes=sample.notes, error=error, page="samples/" + name + ".md")
    print(json.dumps({"id": name, "status": status, "images": len(sample.images), "error": error}), flush=True)
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--only")
    parser.add_argument("--resume", action="store_true")
    args = parser.parse_args()
    for d in ("assets", "records", "samples"): (OUT / d).mkdir(exist_ok=True)
    specs = json.loads((OUT / "sources.json").read_text())
    previous = {r["id"]: r for r in json.loads((OUT / "coverage.json").read_text())["samples"]} if (OUT / "coverage.json").exists() else {}
    for spec in specs:
        if args.only and spec["id"] not in args.only.split(","): continue
        if args.resume and spec["id"] in previous: continue
        previous[spec["id"]] = export(spec)
        report = {"scope": "Explicit source roots and format variants listed in sources.json; not a full-row dataset audit or throughput benchmark", "samples": [previous[s["id"]] for s in specs if s["id"] in previous]}
        (OUT / "coverage.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")


if __name__ == "__main__": main()

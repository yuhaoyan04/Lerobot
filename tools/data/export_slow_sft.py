"""Export the frozen FineART review episode as wmLLM windows and Qwen-sized SFT views."""
from __future__ import annotations

import argparse
import hashlib
import json
import math
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
from PIL import Image

from fineart_action_protocol import parse_command
from fineart_sft_source import audit_clip, digest, real_segments, require, sim_fork
from robot_profile import DEFAULT_PROFILE_PATH, strict_json
from slow_sft import VERSION, View, compact, fork_views, matched_layouts, real_views

ROOT = Path(__file__).resolve().parents[2]
LOCK = ROOT / "schemas/slow/v0.6/pilot.lock.json"


def lines(path: Path, rows: list) -> None:
    with path.open("x", encoding="utf8") as f:
        for row in rows:
            f.write(compact(row) + "\n")


def assets(path: Path, out: Path, size: tuple[int, int]) -> str:
    data = path.read_bytes()
    name = "images/" + hashlib.sha256(data).hexdigest() + ".jpg"
    if not (out / name).exists():
        with Image.open(path, formats=["JPEG"]) as im:
            require(im.size == size and im.mode == "RGB" and np.asarray(im).mean() >= 3, "Invalid RGB")
        (out / name).write_bytes(data)
    return name


def adapt(path: Path, out: Path) -> tuple[list, list, dict]:
    lock = strict_json(LOCK.read_text())
    require(digest(path) == lock["integrated"], "Unfrozen integrated source")
    sample = strict_json(path.read_text())
    root = path.parent / sample["asset_root"]
    src = sample["source"]
    real, sim = src["real_trajectory"], src["adapted_simulation"]
    files = {"episode_index": root / real["record_index"], "legacy_act": root / real["legacy_act_jsonl"],
             "sim_run": root / sim["run_json"]}
    for key, file in files.items():
        require(digest(file) == lock[key], f"Frozen input mismatch: {key}")
    require(digest(root / real["trajectory_npz"]) == real["trajectory_sha256"]
            and digest(root / sim["trace_npz"]) == sim["trace_sha256"], "Trace digest mismatch")
    ep = strict_json(files["episode_index"].read_text())
    run = strict_json(files["sim_run"].read_text())
    old = [strict_json(s) for s in files["legacy_act"].read_text().splitlines()]
    require(sample["schema_version"] == "fineart_integrated_review_v1"
            and ep["episode"] == run["episode"] == sample["episode"] == lock["source_episode"]
            and ep["split_group"] == sample["split_group"] == run["split_group"]
            and ep["source"]["source_manifest_sha256"] == src["source_manifest_sha256"] == run["input_recipe_sha256"]
            and sim["model_sha256"] == run["model_sha256"] and sim["trace_sha256"] == run["trace_sha256"],
            "Source identity mismatch")
    base = dict(schema_version=VERSION, source_dataset=src["dataset"], source_episode=ep["episode"],
                source_episode_index=ep["episode"], split_group=ep["split_group"], split=lock["split"],
                action_profile=ep["action_protocol"], source_manifest_sha256=src["source_manifest_sha256"])
    segments = real_segments(base, ep, sample, old, root / real["trajectory_npz"])
    old_rows = [(t, files["episode_index"].parent) for t in old]
    stages = {}
    for s in sample["timeline"]:
        if s["fast"]:
            old_rows.append((s["fast"]["turn"], root))
        for stage in s["simulation_stages"]:
            stages[stage["fork_group_id"]] = stage, s["source_action_interval"]
            old_rows.extend((t, root) for t in stage["training_turns"])
    windows = [w for seg in segments for w in seg]
    with np.load(root / sim["trace_npz"], allow_pickle=False) as archive:
        for group in run["groups"]:
            stage, interval = stages.pop(group["fork_group_id"])
            require(group["source_interaction_interval"] == interval, "Wrong source interaction")
            windows.extend(sim_fork(base, run, group, stage, archive).values())
    require(not stages, "Unmatched group")
    # Shared dicts join adjacent endpoints. Replace image paths in copies only.
    for w in windows:
        real_row = w["environment"] == "real"
        parent = files["episode_index"].parent if real_row else root
        for name in ("before", "after"):
            images = {cam: assets(parent / ref, out, (384, 216) if real_row else (640, 360))
                      for cam, ref in w[name]["images"].items()}
            w[name] = dict(w[name], images=images)
    meta = dict(lock=lock, source=src, geometry_lock=ep["geometry_lock_sha256"],
                upstream_codec=ep["wmllm_revision"], sim_builder=run["builder_sha256"],
                split_group=base["split_group"], source_index=path.resolve().relative_to(ROOT).as_posix()
                if path.resolve().is_relative_to(ROOT) else path.name, asset_root=sample["asset_root"])
    return windows, old_rows, meta


def add_probe(path: Path, out: Path, windows: list[dict], meta: dict) -> None:
    """Check the new four runs against the original simulator and the frozen parent."""
    probe = strict_json((path / "probe.json").read_text())
    require(digest(path / "trace.npz") == probe["trace_sha256"], "Probe trace mismatch")
    parent = next(w for w in windows if w.get("fork_group_id") == "ep36743_t1_grasp_v1")
    with np.load(path / "trace.npz", allow_pickle=False) as archive:
        original = archive["parent"]
        require(hashlib.sha256(original.tobytes()).hexdigest() == parent["shared_start_sha256"],
                "Unexpected parent snapshot")
        for w in probe["windows"]:
            start = archive[w["fork_group_id"] + "_shared_start"]
            change = start - original
            require(np.flatnonzero(change).tolist() == [18] and abs(change[18]*1000 - w["layout_dy_mm"]) < 1e-8
                    and w["model_sha256"] == parent["model_sha256"] and w["split_group"] == parent["split_group"]
                    and w["before"]["state"] == parent["before"]["state"]
                    and hashlib.sha256(start.tobytes()).hexdigest() == w["before"]["checkpoint"]
                    and audit_clip(w["clip"], archive, w["before"]["checkpoint"]) == w["after"]["checkpoint"]
                    and w["clip"]["goal"]["passed"] is w["goal_met"]
                    and w["measurement"] == w["clip"]["terminal_observation"], "Probe evidence mismatch")
            for frame in ("before", "after"):
                w[frame]["images"] = {c: assets(path / ref, out, (640, 360))
                                      for c, ref in w[frame]["images"].items()}
            windows.append(w)
    meta["layout_probe"] = dict(path=path.name, trace_sha256=probe["trace_sha256"],
                                probe_sha256=digest(path / "probe.json"), builder_sha256=probe["builder_sha256"])


def project_windows(windows: list[dict]) -> list[list[View]]:
    """Group validated adapter outputs. Never batch unrelated examples by file adjacency."""
    segments, forks, pairs = {}, {}, {}
    for w in windows:
        if w["environment"] == "real":
            segments.setdefault((w["episode_id"], w["segment_id"]), []).append(w)
        elif w["environment"] == "sim" and "layout_pair" in w:
            pairs.setdefault(w["layout_pair"], []).append(w)
        elif w["environment"] == "sim":
            fork = forks.setdefault(w["fork_group_id"], {})
            require(w["branch"] not in fork, "Repeated branch")
            fork[w["branch"]] = w
        else:
            raise ValueError("Unknown observation source")
    groups = [g for segment in segments.values() for g in real_views(segment)]
    # Alternate independently per stage, so grasp and release each see both choices.
    counts = Counter()
    for key in sorted(forks):
        fork = forks[key]
        stage = fork["nominal"]["stage"]
        groups.append(fork_views(fork, reverse=bool(counts[stage] % 2)))
        counts[stage] += 1
    for pair in pairs.values():
        groups.append(matched_layouts(sorted(pair, key=lambda w: (w["layout_dy_mm"], w["option"]))))
    return groups


class QwenMeter:
    """Apply the local chat template and process the actual RGBs, without loading weights."""

    def __init__(self, model: Path):
        import transformers
        from transformers import AutoProcessor
        self.processor = AutoProcessor.from_pretrained(model, local_files_only=True)
        self.info = {"transformers": transformers.__version__, "model": model.name,
                     "processor": type(self.processor).__name__, "enable_thinking": False,
                     "sha256": {f: digest(model / f) for f in (
                         "tokenizer.json", "tokenizer_config.json", "preprocessor_config.json", "chat_template.jinja")}}

    def measure(self, row: dict, root: Path) -> dict:
        p = self.processor
        system, user, answer = row["messages"]
        parts = user["content"].split("<image>")
        require(len(parts) == len(row["images"]) + 1, "Image count mismatch")
        content = []
        for part in parts[:-1]:
            content.extend([{"type": "text", "text": part}, {"type": "image"}])
        content.append({"type": "text", "text": parts[-1]})
        text = p.apply_chat_template([system, dict(user, content=content), answer],
                                     tokenize=False, enable_thinking=False, add_generation_prompt=False)
        images = []
        for ref in row["images"]:
            with Image.open(root / ref) as im:
                images.append(im.convert("RGB"))
        ids = p(images=images, text=[text], return_tensors="pt")["input_ids"][0]
        return {"total": len(ids), "image": int((ids == p.image_token_id).sum()),
                "answer_text": len(p.tokenizer.encode(answer["content"], add_special_tokens=False))}


def stats(counts: list[dict]) -> dict:
    totals = sorted(c["total"] for c in counts)
    if not totals:
        return {"n": 0}
    return {"n": len(totals), "min": totals[0], "p50": totals[(len(totals)-1)//2],
            "p95": totals[math.ceil(.95*len(totals))-1], "max": totals[-1], "sum": sum(totals),
            "max_answer_text": max(c["answer_text"] for c in counts),
            "image_tokens": sorted({c["image"] for c in counts})}


def action_probe(rows: list[dict], lineage: list[dict], paired: bool) -> dict:
    """Adversarial check for prompt shortcuts, using only subtask and candidate commands."""
    examples = []
    for row, info in zip(rows, lineage, strict=True):
        if info["kind"] != "COMPARE" or bool(info["layout_pair"]) != paired:
            continue
        query = strict_json(row["messages"][1]["content"].splitlines()[-1])
        release = query["subtask"].startswith("Release ")
        scores = {}
        for k, candidate in query["candidates"].items():
            commands = [parse_command(c) for step in candidate["action"]["steps"]
                        for cmds in step.values() for c in cmds]
            grip = any(kind == "grip" and (v > 0) == release for kind, _, v in commands)
            lateral = sum(abs(v) for kind, axis, v in commands if kind == "move" and axis in ("x", "y"))
            scores[k] = (int(grip), 0 if release else -lateral)
        guess = None if scores["A"] == scores["B"] else max(scores, key=scores.get)
        expected = strict_json(row["messages"][-1]["content"])["choice"]
        examples.append(dict(line=info["line"], guess=guess, expected=expected,
                             credit=.5 if guess is None else int(guess == expected)))
    return {"credit": sum(e["credit"] for e in examples), "n": len(examples), "examples": examples}


def admit(groups: list[list[View]], meter: QwenMeter, root: Path, budget: int) -> tuple[list, list, list]:
    rows, lineage, rejects = [], [], []
    for group in groups:
        sizes = [meter.measure(v.row, root) for v in group]
        if any(s["total"] > budget for s in sizes):
            rejects.append({"reason": "over_budget", "ids": [v.key for v in group], "sizes": sizes})
            continue
        for v, size in zip(group, sizes, strict=True):
            rows.append(v.row)
            lineage.append(dict(schema_version=VERSION, line=len(rows), sample_id=v.key, kind=v.kind,
                                evidence=v.evidence, tokens=size,
                                row_sha256=hashlib.sha256(compact(v.row).encode()).hexdigest()))
    return rows, lineage, rejects


def export(source: Path, out: Path, model: Path, budget: int, probe: Path | None) -> None:
    out.mkdir(parents=True, exist_ok=False)
    (out / "images").mkdir()
    try:
        windows, old, meta = adapt(source, out)
        if probe:
            add_probe(probe, out, windows, meta)
        lines(out / "trajectory.jsonl", windows)
        reread = [strict_json(s) for s in (out / "trajectory.jsonl").read_text().splitlines()]
        registry = {w["window_id"]: w for w in reread}
        require(reread == windows and len(registry) == len(windows), "Invalid trajectory round-trip")
        groups = project_windows(reread)
        meter = QwenMeter(model)
        rows, lineage, rejects = admit(groups, meter, out, budget)
        for item in lineage:
            w = registry[item["evidence"][-1]]
            for key in ("source_dataset", "source_episode", "split_group", "split", "environment",
                        "fork_group_id", "layout_pair"):
                item[key] = w.get(key)
        require(len({i["sample_id"] for i in lineage}) == len(rows), "Duplicate sample")
        old_sizes = [meter.measure(row, root) for row, root in old]
        kinds = sorted({v.kind for group in groups for v in group})
        n_old = meta["source"]["real_trajectory"]["legacy_act_count"]
        report = {"budget": budget, "unit": "whole_chat_with_images", "accepted": stats([i["tokens"] for i in lineage]),
                  "by_kind": {k: stats([i["tokens"] for i in lineage if i["kind"] == k]) for k in kinds},
                  "baseline_single_camera": stats(old_sizes[:n_old]),
                  "baseline_integrated": stats(old_sizes[n_old:]),
                  "action_only_original": action_probe(rows, lineage, False),
                  "action_only_paired": action_probe(rows, lineage, True),
                  "matched_real_windows": sum(w["environment"] == "real" for w in windows),
                  "matched_sim_branches": sum(w["environment"] == "sim" and "branch" in w for w in windows),
                  "new_probe_branches": sum("layout_pair" in w for w in windows),
                  "rejected_groups": len(rejects), "rejected_rows": sum(len(r["ids"]) for r in rejects)}
        lines(out / "sft.jsonl", rows)
        lines(out / "lineage.jsonl", lineage)
        lines(out / "rejects.jsonl", rejects)
        meta.update(schema_version=VERSION, review_status="review_only", created_at=datetime.now(timezone.utc).isoformat(),
                    field_sources={
                        "real": {"images": "observed:recorded_rgb", "state": "derived:recorded_fk",
                                 "action": "derived:recorded_targets", "object_outcome": "unknown",
                                 "subtask": "observed:source_annotation_or_null",
                                 "predicted_change_mm": "predicted:target_from_recorded_fk_difference"},
                        "sim": {"images": "derived:mujoco_render", "state": "derived:sim_fk",
                                "action": "observed:executed_in_sim", "measurement": "observed:simulator",
                                "subtask": "inferred:reviewed_object_stage", "goal_met": "derived:stage_oracle",
                                "predictions": "predicted:target_from_sim_measurement_and_oracle",
                                "diagnosis": "derived:failed_stage", "check_next": "derived:stage_predicate"}},
                    processor=meter.info, code_sha256={f.name: digest(f) for f in [
                        Path(__file__), *[Path(__file__).with_name(n + ".py") for n in (
                            "slow_sft", "fineart_sft_source", "fineart_action_protocol", "robot_profile")],
                        DEFAULT_PROFILE_PATH]}, files={f.name: digest(f) for f in sorted(out.glob("*.jsonl"))},
                    comparison=report)
        (out / "manifest.json").write_text(json_dumps(meta))
        print(json_dumps(report))
    except Exception as error:
        (out / "FAILED.txt").write_text(f"{type(error).__name__}: {error}\n")
        raise


def json_dumps(value: dict) -> str:
    return json.dumps(value, indent=2, ensure_ascii=False, allow_nan=False) + "\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, required=True, help="Frozen integrated sample.json")
    parser.add_argument("--model", type=Path, required=True, help="Local Qwen3.5 processor directory")
    parser.add_argument("--out", type=Path, required=True, help="New review directory")
    parser.add_argument("--budget", type=int, default=3072)
    parser.add_argument("--probe", type=Path, help="Optional matched layout experiment directory")
    args = parser.parse_args()
    if args.budget <= 0:
        parser.error("Expected a positive budget")
    export(args.source, args.out, args.model, args.budget, args.probe)

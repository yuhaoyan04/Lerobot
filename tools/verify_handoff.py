"""Verify the portable repository offline. Python 3.10+ standard library only."""
from __future__ import annotations

import hashlib
import json
import subprocess
import sys
from collections import Counter
from pathlib import Path

from show_sample import PACKAGE, ROOT, markdown, read_rows

BATCH = ROOT / "review_batch_v1"


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf8"))


def records(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf8").splitlines()]


def inventory() -> None:
    base = ROOT / "all_formats_samples_20261222"
    metadata = read(base / "validation.json")
    for name, checksum in read(base / "files.json")["files"].items():
        require(sha(base / name) == checksum, name)
    sources = [read(file) for file in (base / "records").glob("*.json")]
    require(Counter(r["status"] for r in sources) == metadata["status_counts"], "Inspection status drift")
    require(len(sources) == metadata["inspection_points"] == 112 and
            len(metadata["roots"]) == 47 and not metadata["uncovered_roots"], "Missing inspection")
    require(not any(r["training_export_allowed"] for r in sources), "Inspection promoted to training")
    print("Inventory: 47 source roots, 112 inspections", flush=True)


def review_batch() -> None:
    real = records(BATCH / "sft_chat_real.jsonl")
    sim = records(BATCH / "sft_chat_sim_preview.jsonl")
    groups = records(BATCH / "fork_groups.jsonl")
    require((len(real), len(sim), len(groups)) == (28, 96, 24), "Unexpected v1 batch sizes")
    evidence = {r["sample_id"]: r for r in records(BATCH / "world_state_records.jsonl")}
    require(len(evidence) == len({r["sample_id"] for r in real + sim}) == 124, "Missing v1 evidence")
    for row in real + sim:
        rec = evidence[row["sample_id"]]
        require(row["split_group"] == rec["split_group"] and row["visual_domain"] == rec["visual_domain"],
                row["sample_id"])
        require(row["images"] == list(rec["images_before"].values()) and
                all((BATCH / name).is_file() for name in row["images"]), row["sample_id"])
    for g in groups:
        a, b, r = [evidence[g[role + "_sample"]] for role in ("nominal", "negative", "recovery")]
        require(a["initial_sha256"] == b["initial_sha256"] == g["start_sha256"]
                and b["terminal_sha256"] == r["initial_sha256"] == g["failure_sha256"], g["fork_group_id"])
    print("Review v1: 124 rows, 24 linked forks", flush=True)


def short_windows() -> None:
    manifest = read(PACKAGE / "manifest.json")
    require(manifest["review_status"] == "review_only", "Review status changed")
    for name, expected in manifest["files"].items():
        require(sha(PACKAGE / name) == expected, name)
    for name, expected in manifest["code_sha256"].items():
        folder = "configs/robots" if name.endswith(".json") else "tools/data"
        require(sha(ROOT / folder / name) == expected, name)
    probe = PACKAGE.parent / "probe40"
    meta = manifest["layout_probe"]
    for name, key in (("trace.npz", "trace_sha256"), ("probe.json", "probe_sha256")):
        require(sha(probe / name) == meta[key], name)
    require(sha(probe / "model.mjb") == read(probe / "probe.json")["windows"][0]["model_sha256"],
            "Compiled simulator model changed")
    source = ROOT / manifest["source_index"]
    lock = read(ROOT / "schemas/slow/v0.6/pilot.lock.json")
    require(lock == manifest["lock"] and sha(source) == lock["integrated"], "Frozen input changed")
    real, sim = (manifest["source"][k] for k in ("real_trajectory", "adapted_simulation"))
    for ref, expected in [(real["record_index"], lock["episode_index"]),
                          (real["legacy_act_jsonl"], lock["legacy_act"]),
                          (sim["run_json"], lock["sim_run"]), (sim["trace_npz"], sim["trace_sha256"]),
                          (real["trajectory_npz"], real["trajectory_sha256"])]:
        require(sha(source.parent / manifest["asset_root"] / ref) == expected, ref)
    windows = {w["window_id"]: w for w in read_rows("trajectory.jsonl")}
    require(len(windows) == 303, "Unexpected window count")
    for ref in {v for w in windows.values() for phase in ("before", "after") for v in w[phase]["images"].values()}:
        require(ref == "images/" + sha(PACKAGE / ref) + ".jpg", ref)
    lines = (PACKAGE / "sft.jsonl").read_bytes().splitlines()
    index = read_rows("lineage.jsonl")
    require(len(lines) == len(index) == 440, "Unexpected SFT count")
    for i, (line, item) in enumerate(zip(lines, index, strict=True), 1):
        row = json.loads(line)
        require(item["line"] == i and hashlib.sha256(line).hexdigest() == item["row_sha256"], f"Line {i}")
        require(item["split"] == "review_only" and item["tokens"]["total"] <= 3072, f"Eligibility {i}")
        refs = [windows[k] for k in item["evidence"]]
        cut = refs[0] if item["kind"] in ("ROLLOUT2", "COMPARE") else refs[-1]
        require(row["images"] == list(cut["before"]["images"].values()), f"Wrong input frame {i}")
        messages = row["messages"]
        require([m["role"] for m in messages] == ["system", "user", "assistant"] and
                messages[1]["content"].count("<image>") == len(row["images"]), f"Chat format {i}")
        user = json.loads(messages[1]["content"].splitlines()[-1])
        require(user["mode"] == item["kind"] and user["state"] == cut["before"]["state"], f"Wrong state {i}")
        require(isinstance(json.loads(messages[2]["content"]), dict), f"Bad target {i}")
    a, b = (json.loads(lines[i-1]) for i in (437, 440))
    require(a["messages"][:2] == b["messages"][:2] and a["images"] != b["images"] and
            [json.loads(x["messages"][-1]["content"])["choice"] for x in (a,b)] == ["A", "B"], "Layout test")
    require((ROOT / "docs/SAMPLES.md").read_text(encoding="utf8") == markdown() + "\n", "Sample doc drift")
    print("SLOW v0.6: 303 windows, 440 review rows, matched layout choices A/B")


if __name__ == "__main__":
    inventory()
    subprocess.run([sys.executable, str(ROOT / "production_batch_20261222/verify.py")], check=True)
    review_batch()
    short_windows()

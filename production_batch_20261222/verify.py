"""Portable integrity/reference audit of the published pilot (standard library)."""
import hashlib
import json
from collections import Counter
from pathlib import Path

BASE = Path(__file__).resolve().parent
ROOT = BASE / "release"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def asset(relative):
    p = ROOT / relative
    require(not Path(relative).is_absolute() and ".." not in Path(relative).parts,
            "Unsafe reference: " + relative)
    require(p.resolve().is_relative_to(ROOT.resolve()) and p.is_file(),
            "Missing reference: " + relative)
    return p


def read(path):
    with path.open(encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def main():
    manifest = json.loads((ROOT / "files.json").read_text())["files"]
    actual = {p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*") if p.is_file()}
    require(actual == set(manifest) | {"files.json"}, "Release file inventory changed")
    require(not any(p.is_symlink() for p in ROOT.rglob("*")), "Symlink in release")
    for name, expected in manifest.items():
        require(hashlib.sha256(asset(name).read_bytes()).hexdigest() == expected,
                "File digest changed: " + name)
    provenance = json.loads((BASE / "provenance.json").read_text())
    require(hashlib.sha256((ROOT / "files.json").read_bytes()).hexdigest() ==
            provenance["source_manifest_sha256"], "Original manifest changed")
    rows = read(ROOT / "records.jsonl")
    require(len(rows) == 147, "Expected 147 records")
    require(len({r["record_id"] for r in rows}) == len(rows), "Duplicate record ID")
    candidate_files = {"train": "sft", "validation": "evaluation", "sealed": "sealed", "unassigned": "review_only"}
    candidates = {}
    for split, prefix in candidate_files.items():
        for c in read(ROOT / (prefix + "_candidates.jsonl")):
            require(c["record_id"] not in candidates, "Repeated candidate")
            candidates[c["record_id"]] = (split, c)
    require(len(candidates) == 147, "Incomplete candidates")
    require(not read(ROOT / "sft_train.jsonl"), "Unexpected approved training rows")
    groups, forks = {}, {}
    for row in rows:
        require(row["schema_version"] == "wm_sample_v1", "Unexpected schema")
        require(row["review"]["status"] == "pending" and not row["training_export_allowed"], "Review status changed")
        require(row["eligibility"]["claim"] != "real_aligned", "Unexpected real equivalence")
        if row["observations"]["domain"] == "real":
            require(row["eligibility"]["counterfactual"] == "blocked", "Real CF not blocked")
        for phase in ("before", "after"):
            for frame in row["observations"][phase]:
                asset(frame["asset_ref"])
        for key, value in row["labels"].items():
            if key.endswith("_ref") and value:
                asset(value)
        fork = row.get("fork")
        if fork:
            ref = fork["segments_ref"]
            if ref not in forks:
                forks[ref] = read(asset(ref))
            keys = ("fork_group_id", "comparison_id", "branch_id")
            matching = [f for f in forks[ref] if all(f[k] == fork[k] for k in keys)]
            require(len(matching) == 1, "Missing/ambiguous fork")
        split, c = candidates[row["record_id"]]
        require(split == row["split"]["name"], "Candidate split mismatch")
        frames = row["observations"]["before"]
        if row["sample_type"] == "compare":
            frames = frames + row["observations"]["after"]
        require(c["images"] == [f["asset_ref"] for f in frames], "Forward image policy mismatch")
        for group in (row["split"]["group_id"], *row["split"]["aliases"], *row["source"]["parent_unit_ids"]):
            require(group not in groups or groups[group] == split, "Cross-split group")
            groups[group] = split
    print(json.dumps({"status": "passed", "files_verified": len(manifest), "records": len(rows),
                      "domains": dict(Counter(r["observations"]["domain"] for r in rows)),
                      "types": dict(Counter(r["sample_type"] for r in rows)),
                      "splits": dict(Counter(r["split"]["name"] for r in rows)),
                      "approved_training_rows": 0}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

"""Verify inspection coverage, relative media, original asset hashes and Markdown links."""
import hashlib
import json
import re
from pathlib import Path

BASE = Path(__file__).resolve().parent


def require(value, reason):
    if not value:
        raise ValueError(reason)


def main():
    manifest_path = BASE / "files.json"
    if manifest_path.exists():
        manifest = json.loads(manifest_path.read_text())["files"]
        for name, sha in manifest.items():
            path = BASE / name
            require(path.resolve().is_relative_to(BASE) and path.is_file(), "Missing/unsafe artifact")
            require(hashlib.sha256(path.read_bytes()).hexdigest() == sha, "Artifact digest mismatch: " + name)
    specs = json.loads((BASE / "sources.json").read_text())
    coverage = json.loads((BASE / "coverage.json").read_text())["samples"]
    validation = json.loads((BASE / "validation.json").read_text())
    require({s["id"] for s in specs} == {s["id"] for s in coverage}, "Incomplete inspection coverage")
    require(not validation["uncovered_roots"], "Missing original source roots")
    refs = set()
    for sample in coverage:
        record = json.loads((BASE / "records" / (sample["id"] + ".json")).read_text())
        require(not record["training_export_allowed"], "Inspection incorrectly released for training")
        require(record["status"] == sample["status"], "Status mismatch")
        require(record["format"] == sample["format"], "Format mismatch")
        require((BASE / sample["page"]).is_file(), "Missing Markdown page")
        if record["status"] == "sampled":
            require(record["row_preview"], "Empty record called a sample")
        for image in record["media"]:
            path = BASE / image["asset_ref"]
            require(path.resolve().is_relative_to(BASE) and path.is_file(), "Missing/unsafe media")
            require(hashlib.sha256(path.read_bytes()).hexdigest() == image["sha256"], "Media digest mismatch")
            refs.add(image["asset_ref"])
    links = 0
    for page in [BASE / "README.md", *sorted((BASE / "samples").glob("*.md"))]:
        text = re.sub(r"^```[^\n]*\n.*?^```\s*$", "", page.read_text(), flags=re.M | re.S)
        for target in re.findall(r"!?\[[^\]]*\]\(([^)]+)\)", text):
            if "://" in target or target.startswith("#"):
                continue
            require((page.parent / target.split("#", 1)[0]).exists(), f"Broken link in {page.name}: {target}")
            links += 1
    print(json.dumps({"status": "passed", "source_roots": validation["source_roots_checked"],
                      "inspection_points": len(coverage), "format_variants": validation["format_variants"],
                      "status_counts": validation["status_counts"], "unique_media_verified": len(refs),
                      "markdown_links_checked": links, "training_released": 0}, ensure_ascii=False, indent=2))


if __name__ == "__main__": main()

"""Tests for the offline reader, generated examples and handoff catalog."""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from show_sample import PACKAGE, ROOT, example, markdown


def test_inputs_exclude_audit_and_show_different_views():
    a, b = (example(line, inputs_only=True) for line in (437, 440))
    assert a.keys() == b.keys() == {"messages", "images"}
    assert a["messages"] == b["messages"]
    assert [msg["role"] for msg in a["messages"]] == ["system", "user"]
    assert a["images"] != b["images"]
    assert all((PACKAGE / ref).is_file() for ref in a["images"] + b["images"])


def test_recovery_evidence_is_ordered():
    sample = example(404)
    failure, recovery = sample["audit"]
    assert failure["after"] == recovery["before"]
    assert sample["sft"]["images"] == list(recovery["before"]["images"].values())
    for index in (0, 441):
        with pytest.raises(ValueError):
            example(index)


def test_catalog_matches_actual_examples():
    catalog = json.loads((ROOT / "catalog.json").read_text())
    for section in catalog["collections"]:
        for field in ("index", "schema", "rows", "lineage", "evidence", "groups"):
            if field in section:
                assert (ROOT / section[field]).is_file()
    latest = next(c for c in catalog["collections"] if c["id"] == "slow_sft_v0.6")
    totals = json.loads((ROOT / latest["index"]).read_text())["comparison"]["accepted"]
    assert latest["count"] == totals["n"]
    for key in ("p50", "p95", "max"):
        assert latest["lengths"][key] == totals[key]
    for mode, numbers in latest["example_lines"].items():
        for number in numbers:
            assert example(number)["lineage"]["kind"] == mode
    assert markdown() + "\n" == (ROOT / "docs/SAMPLES.md").read_text()

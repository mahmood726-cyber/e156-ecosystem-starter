#!/usr/bin/env python3
"""Audit declared PSX visual evidence coverage. Does not inspect the DOM or validate science."""
import json
import sys
from collections import Counter
from pathlib import Path

STAGES = ("screening", "extraction", "risk-of-bias", "plots")
SOURCE_KINDS = ("original-crop", "original-page", "registry-render")
STATUS = ("ready", "held", "not-loaded", "citation-only")

def audit(m):
    fields = m.get("items", [])
    errors = []
    counts = {stage: Counter() for stage in STAGES}
    if not fields:
        errors.append("Manifest has no items")
    by_id = {}
    for row in fields:
        key = row.get("id")
        if not isinstance(key, str) or not key or key in by_id:
            errors.append(f"Missing or duplicate item ID: {key!r}")
        else:
            by_id[key] = row
    for row in fields:
        key, stage, status = (row.get(k) for k in ("id", "stage", "status"))
        if stage not in STAGES or status not in STATUS:
            errors.append(f"{key}: invalid stage or status")
            continue
        counts[stage][status] += 1
        if status != "ready":
            if not row.get("hold_reason"):
                errors.append(f"{key}: unresolved mock-up requires reason")
            if row.get("human_verified") is True:
                errors.append(f"{key}: unresolved visuals cannot claim human verification here")
            continue
        for k in ("question_or_value", "reviewer_label", "connector_id"):
            if not row.get(k):
                errors.append(f"{key}: missing {k}")
        if stage in ("screening", "risk-of-bias") and not row.get("criterion_or_question_id"):
            errors.append(f"{key}: needs a specific criterion or signalling question")
        if row.get("human_verified") is True and not row.get("verification_event_id"):
            errors.append(f"{key}: independent human confirmation requires event reference")
        if row.get("calculated"):
            ids = row.get("input_ids", [])
            if stage != "plots" or not ids or len(ids) != len(set(ids)) or not row.get("calculation_receipt"):
                errors.append(f"{key}: computed mark requires distinct inputs and calculation receipt")
            for i in ids:
                src = by_id.get(i, {})
                if src.get("calculated") or src.get("status") != "ready" or not src.get("source"):
                    errors.append(f"{key}: missing original ready evidence for calculated input {i}")
            continue
        e = row.get("source", {})
        for k in ("kind", "canonical_url", "version", "locator", "asset", "target_id", "target_label"):
            if not e.get(k):
                errors.append(f"{key}: source missing {k}")
        if e.get("kind") not in SOURCE_KINDS:
            errors.append(f"{key}: original or versioned structured registry view required")
        if not e.get("target_label") or e.get("target_label") != row.get("reviewer_label"):
            errors.append(f"{key}: visible label does not match source target")
        if e.get("kind") == "registry-render" and (not e.get("json_pointer") or not e.get("record_id")):
            errors.append(f"{key}: structured view must point at exact registry data and record")
        if e.get("kind") in ("original-crop", "original-page") and not e.get("reuse_basis"):
            errors.append(f"{key}: source image reuse basis not documented")
        expected = "hover-tap-focus" if stage == "plots" else "visible-on-load"
        if row.get("interaction") != expected:
            errors.append(f"{key}: expected visual display {expected}")
    gates = {s: {"total": sum(counts[s].values()), "ready": counts[s]["ready"],
                 "held_or_missing": sum(n for k, n in counts[s].items() if k != "ready")}
             for s in STAGES}
    for stage, c in gates.items():
        declared = m.get("expected_totals", {}).get(stage)
        if not isinstance(declared, int) or declared <= 0 or declared != c["total"]:
            errors.append(f"{stage}: compare against positive expected inventory, not a sample count")
    return {"stages": gates, "errors": errors,
            "declared_coverage_complete": not errors and all(c["held_or_missing"] == 0 for c in gates.values())}

def fixture():
    a = {"kind":"original-crop","asset":"example.png","canonical_url":"https://example.org/source",
         "locator":"Table 2, column 3","target_id":"A1","target_label":"A1","version":"fixture-v1",
         "reuse_basis":"synthetic test only"}
    rows = [dict(id=f"id-{stage}", stage=stage, status="ready", question_or_value="Example",
                 reviewer_label="A1", connector_id=f"wire-{stage}", criterion_or_question_id="question-A",
                 interaction="hover-tap-focus" if stage=="plots" else "visible-on-load",source=dict(a))
            for stage in STAGES]
    rows.append(dict(id="calc",stage="plots",status="ready",question_or_value="Pooled",
                     reviewer_label="M1",connector_id="wire-model", calculated=True,
                     calculation_receipt="model.json",input_ids=["id-extraction","id-plots"]))
    return dict(items=rows,expected_totals={s:(2 if s=="plots" else 1) for s in STAGES})

def tests():
    assert audit(fixture())["declared_coverage_complete"]
    m=fixture(); m["items"][0]["source"]["target_label"]="B1"; assert audit(m)["errors"]
    m=fixture(); m["items"][1]["status"]="citation-only";m["items"][1]["hold_reason"]="Need exact source"; assert not audit(m)["declared_coverage_complete"]
    m=fixture(); m["items"][2]["human_verified"]=True; assert audit(m)["errors"]
    m=fixture(); del m["items"][0]["criterion_or_question_id"]; assert audit(m)["errors"]
    m=fixture(); m["items"][0]["source"]["kind"]="transcribed"; assert audit(m)["errors"]
    m=fixture(); m["items"][1]["source"].update(kind="registry-render"); assert audit(m)["errors"]
    m=fixture(); m["items"][-1]["input_ids"]=["unknown"]; assert audit(m)["errors"]
    m=fixture(); m["items"][1]["interaction"]="click-only"; assert audit(m)["errors"]
    m=fixture(); m["items"].pop(); assert audit(m)["errors"]
    m=fixture(); m["items"][0]["status"]="held";m["items"][0]["hold_reason"]="Source ambiguous"; x=audit(m); assert not x["errors"] and x["stages"]["screening"]["held_or_missing"]==1 and not x["declared_coverage_complete"]
    print("11 checks passed")

if __name__ == "__main__":
    if sys.argv[1:] == ["--test"]:
        tests()
    elif len(sys.argv) == 2:
        report = audit(json.loads(Path(sys.argv[1]).read_text()))
        print(json.dumps(report, indent=2))
        sys.exit(0 if report["declared_coverage_complete"] else 1)
    else:
        sys.exit("Usage: visual-coverage.py MANIFEST.json | --test")

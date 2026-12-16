"""Build a derived candidate view; never overwrite historic inputs."""
import csv, hashlib, io, json
from pathlib import Path

ALLOWED = {"source_status", "source_url", "mortality_source_locator"}

def apply_overlay(raw, overlay):
    if hashlib.sha256(raw).hexdigest() != overlay["base_sha256"]:
        raise ValueError("base hash mismatch")
    if overlay["release_status"] != "HOLD" or overlay["numeric_inputs_changed"] is not False:
        raise ValueError("invalid release status")
    reader = csv.DictReader(io.StringIO(raw.decode("utf-8")))
    rows = list(reader)
    if len({r["nct"] for r in rows}) != len(rows):
        raise ValueError("duplicate registry ID")
    changes = overlay["changes"]
    if len({c["nct"] for c in changes}) != len(changes):
        raise ValueError("duplicate overlay target")
    for change in changes:
        matches = [r for r in rows if r["nct"] == change["nct"]]
        if len(matches) != 1 or change["human_verified"] is not False:
            raise ValueError("invalid target or signoff")
        if not set(change["fields"]) <= ALLOWED:
            raise ValueError("non-provenance change")
        if matches[0]["human_verified"].lower() != "false":
            raise ValueError("existing signoff requires adjudication")
        matches[0].update(change["fields"])
    out = io.StringIO(newline="")
    writer = csv.DictWriter(out, fieldnames=reader.fieldnames, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return out.getvalue()

if __name__ == "__main__":
    p = Path(__file__).parent
    overlay = json.loads((p/"provenance_overlay_v28.json").read_text())
    result = apply_overlay((p/overlay["base_file"]).read_bytes(), overlay)
    (p/"candidate_PROVISIONAL_v28.csv").write_text(result)

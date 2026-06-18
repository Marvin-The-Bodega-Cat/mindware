#!/usr/bin/env python3
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED_TOP = ["schema_version", "run_id", "artifact_intent", "blocks", "mind", "beamline", "artifact", "proof_of_search"]


def fail(path: Path, message: str) -> int:
    print(f"invalid: {path}: {message}", file=sys.stderr)
    return 1


def validate(path: Path) -> int:
    try:
        data = json.loads(path.read_text())
    except Exception as exc:
        return fail(path, f"cannot parse JSON: {exc}")

    for key in REQUIRED_TOP:
        if key not in data:
            return fail(path, f"missing top-level key {key!r}")

    if data["schema_version"] != "mindware.bta.run.v1":
        return fail(path, "schema_version must be mindware.bta.run.v1")

    blocks = data.get("blocks")
    if not isinstance(blocks, list) or not blocks:
        return fail(path, "blocks must be a non-empty list")
    block_ids = set()
    for block in blocks:
        if not isinstance(block, dict):
            return fail(path, "each block must be an object")
        for key in ["id", "title", "provenance", "rights", "claims", "known_limits"]:
            if key not in block:
                return fail(path, f"block missing {key!r}")
        if "source_uri" not in block and "source_note" not in block:
            return fail(path, f"block {block.get('id')} must have source_uri or source_note")
        block_ids.add(block["id"])

    mind = data.get("mind")
    if not isinstance(mind, dict):
        return fail(path, "mind must be an object")
    for key in ["id", "name", "strategy", "feedback_policy", "collapse_criteria"]:
        if key not in mind:
            return fail(path, f"mind missing {key!r}")
    if not mind.get("collapse_criteria"):
        return fail(path, "mind collapse_criteria must be non-empty")

    beamline = data.get("beamline")
    phases = beamline.get("phases") if isinstance(beamline, dict) else None
    if not isinstance(phases, list) or len(phases) < 3:
        return fail(path, "beamline.phases must contain at least three phases")
    phase_names = {p.get("name") for p in phases if isinstance(p, dict)}
    if "collapse" not in phase_names:
        return fail(path, "beamline must include a collapse phase")
    for phase in phases:
        for key in ["name", "action", "receipt"]:
            if key not in phase:
                return fail(path, f"beamline phase missing {key!r}")

    artifact = data.get("artifact")
    if not isinstance(artifact, dict):
        return fail(path, "artifact must be an object")
    for key in ["id", "type", "title", "collapse_decision"]:
        if key not in artifact:
            return fail(path, f"artifact missing {key!r}")
    if len(artifact.get("collapse_decision", "")) < 10:
        return fail(path, "artifact collapse_decision is too short")

    receipts = data.get("proof_of_search")
    if not isinstance(receipts, list) or not receipts:
        return fail(path, "proof_of_search must be a non-empty list")
    receipt_ids = {r.get("id") for r in receipts if isinstance(r, dict)}
    for phase in phases:
        if phase["receipt"] not in receipt_ids:
            return fail(path, f"phase {phase['name']!r} references missing receipt {phase['receipt']!r}")

    print(f"valid: {path}")
    print(f"  blocks: {len(blocks)}")
    print(f"  subminds: {len(mind.get('subminds', []))}")
    print(f"  phases: {len(phases)}")
    print(f"  receipts: {len(receipts)}")
    return 0


def main(argv: list[str]) -> int:
    if not argv:
        argv = ["examples/minimal-bta-run.json"]
    status = 0
    for arg in argv:
        path = Path(arg)
        if not path.is_absolute():
            path = ROOT / path
        status |= validate(path)
    return status


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))

#!/usr/bin/env python3
"""Pilot tests: five panels vs FIRST-FIVE, uncertain case, hand/machine."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))
from suzani_id import identify

EX = Path(__file__).parent.parent / "examples"
def load(n): return json.loads((EX / f"{n}.json").read_text())
def top_ids(r, n=2): return [c["id"] for c in r["candidate_scores"][:n]]

# Five panels vs FIRST-FIVE-2026-12-26 calls
r = identify(load("panel-1"))
assert r["verdict"] == "decided" and "Tashkent palak" in r["call"], r
r = identify(load("panel-2"))
assert r["verdict"] == "uncertain_no_lean" and top_ids(r) == ["shakhrisabz", "samarkand"], r
r = identify(load("panel-3"))
assert r["verdict"] == "uncertain_no_lean" and top_ids(r) == ["samarkand", "tashkent_palak"], r
assert r["hand_machine"]["machine_score"] == 2  # identical repeats, front only
assert r["hand_machine"]["verdict"] == "insufficient_evidence_reverse_not_examined"
r = identify(load("panel-4"))
assert r["verdict"] == "uncertain_no_lean", r
assert {c["id"] for c in r["candidate_scores"][:2]} == {"tashkent_palak", "shakhrisabz"}
assert r["candidate_scores"][0]["score"] == r["candidate_scores"][1]["score"]  # hybrid tie
r = identify(load("panel-5"))
assert r["verdict"] == "uncertain_no_lean", r
assert top_ids(r, 3) == ["bukhara", "fergana", "tajik_khujand_istaravshan"], r

# Sparse features -> uncertain, no lean, missing evidence named
r = identify({"id": "sparse", "ground_color_family": "red"})
assert r["verdict"] == "uncertain_no_lean" and r["call"] is None, r
assert any("reverse" in m for m in r["missing_evidence"])

# Empty -> uncertain, no candidates forced
r = identify({"id": "empty"})
assert r["verdict"] == "uncertain_no_lean" and r["call"] is None

# Seller claim never scored: same features, wild claim, same result
a = identify(load("panel-1"))
b_raw = load("panel-1"); b_raw["seller_claim"] = "antique Bukhara, hand made, 19th century"
b = identify(b_raw)
assert a["call"] == b["call"] and a["candidate_scores"] == b["candidate_scores"]

# Hand/machine synthetic reverse evidence
hand = identify({"id": "syn-hand", "stitch": "chain", "reverse": {
    "available": True, "motif_twins_vary": True, "stitch_irregular": True,
    "knots_floats_reverse": True, "seam_pattern_shift": True}})
assert hand["hand_machine"]["verdict"] == "hand_evidence_lean", hand
mach = identify({"id": "syn-mach", "stitch": "chain", "reverse": {
    "available": True, "identical_repeats": True, "metronome_stitch": True,
    "even_bobbin_reverse": True, "stabilizer_reverse": True}})
assert mach["hand_machine"]["verdict"] == "machine_evidence_lean", mach
mixed = identify({"id": "syn-mixed", "reverse": {
    "available": True, "motif_twins_vary": True, "identical_repeats": True,
    "stitch_irregular": True, "even_bobbin_reverse": True}})
assert mixed["hand_machine"]["verdict"] == "mixed_evidence_no_lean", mixed
# Chain alone: no hand/machine points
chain = identify({"id": "syn-chain", "stitch": "chain", "reverse": {"available": True}})
assert chain["hand_machine"]["hand_score"] == chain["hand_machine"]["machine_score"] == 0

print("all tests passed")

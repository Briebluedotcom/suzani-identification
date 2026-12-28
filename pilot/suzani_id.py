#!/usr/bin/env python3
"""Suzani ID pilot v0.1: feature checklist -> deterministic rules.

Mirrors Chud Thai pilot discipline: a human (later, a vision model) reports
only visible features, never a style name; rules decide; uncertain stays
uncertain with no lean. Regional name = design type, not provenance.
Seller claim is recorded separately and NEVER scored. No price calls.
Hand/machine evidence is scored separately from town-type and is an
evidence lean, never proof. Chain stitch alone proves nothing
(machine chain stitch in Uzbekistan since early 20th c.).

Usage:
  python3 suzani_id.py features.json
  python3 suzani_id.py features.json --report   # markdown provenance report
"""
import argparse, json, sys
from pathlib import Path

TAX = json.loads((Path(__file__).parent / "taxonomy.json").read_text())

FEATURES = {
    "id": "unnamed", "object_type": "unknown", "ground_color_family": "unknown",
    "ground_material": "unknown", "layout": "unknown", "motif_scale": "unknown",
    "motif_types": [], "border_type": "unknown", "coverage": "unknown",
    "palette": "unknown", "stitch": "unknown", "dimensions_cm": None,
    "reverse": {}, "seller_claim": None, "notes": "",
}
# Reverse / construction evidence fields (True/False/None=not examined)
REVERSE_FIELDS = ["available", "identical_repeats", "motif_twins_vary",
    "stitch_irregular", "knots_floats_reverse", "even_bobbin_reverse",
    "stabilizer_reverse", "traveling_threads_front",
    "bobbin_color_absent_front", "metronome_stitch", "single_wide_sheet",
    "strip_seams", "seam_pattern_shift", "drawn_outline_visible"]

HAND = {"motif_twins_vary": (2, "motif twins similar, not identical"),
        "stitch_irregular": (2, "irregular stitch length/tension"),
        "knots_floats_reverse": (1, "knots/floats on reverse"),
        "seam_pattern_shift": (1, "pattern steps at strip seams (construction)"),
        "drawn_outline_visible": (1, "drawn outline showing")}
MACHINE = {"identical_repeats": (2, "identical repeats / ruler regularity"),
           "metronome_stitch": (2, "metronome-even stitch"),
           "even_bobbin_reverse": (2, "even bobbin thread on reverse"),
           "stabilizer_reverse": (2, "stabilizer on reverse"),
           "traveling_threads_front": (1, "traveling threads on front"),
           "bobbin_color_absent_front": (1, "bobbin colour absent from front"),
           "single_wide_sheet": (1, "single wide factory sheet, no strip seams")}

def known_fields(f):
    n = 0
    for k in ("object_type", "ground_color_family", "ground_material",
              "layout", "motif_scale", "border_type", "coverage",
              "palette", "stitch"):
        if f.get(k) not in (None, "unknown"):
            n += 1
    if f.get("motif_types"):
        n += 1
    return n

def score_type(t, f):
    score, ev_for, ev_against = 0, [], []
    def hit(sig):
        v = f.get(sig["field"])
        if isinstance(v, list):
            return bool(set(v) & set(sig["values"]))
        return v in sig["values"]
    for sig in t["signals"]:
        if hit(sig):
            score += sig["weight"]
            ev_for.append(f"+{sig['weight']} {sig['field']}={f.get(sig['field'])} — {sig['note']}")
    for sig in t.get("against", []):
        if hit(sig):
            score -= sig["weight"]
            ev_against.append(f"-{sig['weight']} {sig['field']}={f.get(sig['field'])} — {sig['note']}")
    return {"id": t["id"], "name": t["name"], "score": score,
            "evidence_for": ev_for, "evidence_against": ev_against,
            "conflicts": t.get("conflicts", [])}

def hand_machine(f):
    r = f.get("reverse") or {}
    hs = sum(w for k, (w, _) in HAND.items() if r.get(k) is True)
    ms = sum(w for k, (w, _) in MACHINE.items() if r.get(k) is True)
    ev = [f"hand +{w}: {note}" for k, (w, note) in HAND.items() if r.get(k) is True]
    ev += [f"machine +{w}: {note}" for k, (w, note) in MACHINE.items() if r.get(k) is True]
    notes = ["evidence lean only, never proof; neat-vs-messy back test rejected "
             "(guides contradict); stitch structure > tidiness"]
    if f.get("stitch") == "chain":
        notes.append("chain stitch alone proves neither hand nor machine")
    if not r.get("available"):
        verdict = "insufficient_evidence_reverse_not_examined"
    elif hs + ms < 3:
        verdict = "insufficient_evidence"
    elif hs - ms >= 3:
        verdict = "hand_evidence_lean"
    elif ms - hs >= 3:
        verdict = "machine_evidence_lean"
    else:
        verdict = "mixed_evidence_no_lean"
    return {"hand_score": hs, "machine_score": ms, "verdict": verdict,
            "evidence": ev, "notes": notes}

def missing(f):
    m, r = [], f.get("reverse") or {}
    if not r.get("available"):
        m += ["reverse full + close photos", "stitch macro with coin for scale"]
    if f.get("stitch") in (None, "unknown"):
        m.append("stitch structure (front+back macro; record structure, not label)")
    if not f.get("dimensions_cm"):
        m.append("dimensions + weight")
    if r.get("strip_seams") is None:
        m.append("panel seams/joins + pattern shift at seams")
    if f.get("ground_material") in (None, "unknown"):
        m.append("ground weave/material")
    m.append("edge/fringe + thread sheen/fibre (no burn test)")
    return m

def identify(raw):
    f = {**FEATURES, **raw}
    ranked = sorted((score_type(t, f) for t in TAX["types"]),
                    key=lambda x: -x["score"])
    ranked = [c for c in ranked if c["score"] > 0]
    known = known_fields(f)
    top = ranked[0] if ranked else None
    second = ranked[1]["score"] if len(ranked) > 1 else 0
    # Decided only on strong, separated evidence (margin>=4: Bukhara/Fergana/
    # Tajik profiles overlap and museum labels over-attribute Bukhara). Otherwise uncertain,
    # NO lean: ranked list is candidates, not a ranking to trust.
    if top and known >= 4 and top["score"] >= 7 and top["score"] - second >= 4:
        verdict, call = "decided", top["name"]
        candidates = [top["name"]]
    else:
        verdict, call = "uncertain_no_lean", None
        candidates = [c["name"] for c in ranked[:4]]
    return {
        "id": f["id"], "verdict": verdict, "call": call,
        "candidates": candidates,
        "candidate_scores": ranked,
        "known_feature_fields": known,
        "hand_machine": hand_machine(f),
        "missing_evidence": missing(f),
        "seller_claim_recorded_separately_not_scored": f.get("seller_claim"),
        "limits": ["design type, not provenance; designs travel",
                   "town labels are debated convention; UNESCO 02259 has no regional taxonomy",
                   "no price call", "human verifies every identification"],
        "inference_label": "all calls are inference from supplied features",
    }

def report(raw, res):
    f = {**FEATURES, **raw}
    L = [f"# Provenance report — {res['id']}", "",
         f"**Verdict:** {res['verdict']}" +
         (f" — {res['call']}" if res["call"] else " (no lean)"),
         f"**Candidates:** {'; '.join(res['candidates']) or 'none scored'}",
         "", "## Features supplied (visible only)"]
    for k in ("object_type", "ground_color_family", "ground_material",
              "layout", "motif_scale", "motif_types", "border_type",
              "coverage", "palette", "stitch", "dimensions_cm"):
        L.append(f"- {k}: {f.get(k)}")
    L += ["", "## Evidence by candidate [inference]"]
    for c in res["candidate_scores"][:4]:
        L.append(f"### {c['name']} — score {c['score']}")
        L += [f"- for: {e}" for e in c["evidence_for"]]
        L += [f"- against: {e}" for e in c["evidence_against"]]
        L += [f"- source conflict: {x}" for x in c["conflicts"]]
    hm = res["hand_machine"]
    L += ["", "## Hand / machine (separate from town-type)",
          f"hand {hm['hand_score']} vs machine {hm['machine_score']} — {hm['verdict']}"]
    L += [f"- {e}" for e in hm["evidence"]] + [f"- note: {n}" for n in hm["notes"]]
    L += ["", "## Comparators",
          "PLACEHOLDER: attach labelled CC0 reference pieces "
          "(REFERENCE-SET-2026-12-28.md) once retrieval lands; "
          "museum label is caption fact, not proof.",
          "", "## Missing evidence"]
    L += [f"- {m}" for m in res["missing_evidence"]]
    L += ["", "## Seller claim (recorded after call, never scored)",
          str(res["seller_claim_recorded_separately_not_scored"]),
          "", "## Limits"] + [f"- {x}" for x in res["limits"]]
    return "\n".join(L) + "\n"

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("features")
    ap.add_argument("--report", action="store_true")
    a = ap.parse_args()
    raw = json.loads(Path(a.features).read_text())
    res = identify(raw)
    print(report(raw, res) if a.report else json.dumps(res, indent=1))

if __name__ == "__main__":
    main()

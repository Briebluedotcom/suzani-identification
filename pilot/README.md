# Suzani ID pilot v0.1 (Dec 28, 2026)

Deterministic rules engine mirroring Chud Thai pilot discipline: visible
features in, rules decide, uncertain stays uncertain with no lean.
Regional name = design type, not provenance. Seller claim recorded
separately, never scored. No price calls. Human verifies.

## Run
```
python3 suzani_id.py examples/panel-1.json            # JSON verdict
python3 suzani_id.py examples/panel-1.json --report   # markdown provenance report
python3 tests/test_suzani_id.py
```
Stdlib only. Feature schema + weighted signals + source conflicts live in
`taxonomy.json` (from SOURCES-DRAFT-2026-12-28.md Tier 3 table; no invented
diagnostics — gaps/conflicts flagged per type).

## Verdict logic
- `decided` only if ≥4 known feature fields, top score ≥7, margin ≥4
  (margin high because Bukhara/Fergana/Tajik profiles overlap and museum
  labels over-attribute Bukhara: 24/39 CC0 reference pieces).
- Otherwise `uncertain_no_lean` with ranked candidates — candidates are
  not a lean.
- Hand/machine scored separately: evidence lean only, never proof.
  Reverse not examined = insufficient evidence. Chain stitch alone = 0.
  Neat-vs-messy back test rejected.

## Five-panel check (fronts only, vs FIRST-FIVE-2026-12-26)
1. decided Tashkent palak (8, margin 5) — matches strongest palak read.
2. uncertain Shakhrisabz 6 / Samarkand 5 — matches slash call.
3. uncertain Samarkand 6 / Tashkent 4; machine score 2 front-only,
   reverse decides — matches.
4. uncertain tie Tashkent palak 6 / Shakhrisabz 6 — matches hybrid call.
5. uncertain Bukhara 8 / Fergana 5 / Tajik 4 — matches multi-candidate
   call (initial margin-3 threshold decided Bukhara; raised to 4, above).

## What pilot does NOT do
- No image ML / no photo input yet — human fills feature JSON.
  DINO retrieval against 39-piece CC0 reference set is later work;
  retrieval = evidence, not classifier (Chud Thai lesson).
- No comparator attachment yet (report placeholder).
- No age, fibre, or price calls. No provenance claim.
- Taxonomy weights are pilot heuristics from tendency profiles, not
  measured diagnostics; blind test on labelled pieces still owed.

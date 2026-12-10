# Blank-slate Step 1 — Two Differing Things: the Distinction Table (2026-12-10)

Seal: `blank_slate/step1/SEALED_RULES.md`, sealed 2026-12-10 06:56 EST, SHA-256 `9fa20bf99987e338cd09bdc6566880cd15cbd652436f1172ad257922b7a30f8a`.
Input: the sole axiom **"Two rocks that differ."** No prior file read. Verification: `blank_slate/step1/step1_count.py` (exact integers, no floats).

## 1.0 Notation needed just to write the axiom down — SUPPLIED
- **N1 (SUPPLIED):** two symbols `a`, `b` naming the rocks; the collection `R = {a, b}`.
- **N2 (SUPPLIED):** equality `=` on written symbols, reflexive (`a = a`, `b = b`).
- **N3 (SUPPLIED):** "differ" written `≠`, meaning "not `=`"; symmetric (`x ≠ y` iff `y ≠ x`) as part of the meaning of "differ".
- **N4 (SUPPLIED):** counting with whole numbers `0, 1, 2, …`.
- **N5 (SUPPLIED):** ordered-pair notation `(x, y)` with componentwise equality, needed only to write "compare `x` with `y`".
- **N6 (SUPPLIED):** a comparison returns one of two outcomes, written `same` / `differ`.

## 1.1 Counts
- **D1 (DERIVED from axiom + N1, N4):** number of rocks `|R| = 2`.
- **D2 (DERIVED from axiom + N3):** `a ≠ b`.
- **D3 (DERIVED, N5):** ordered comparisons `R × R` = `2 × 2 = 4` cells: `(a,a), (a,b), (b,a), (b,b)`.
- **D4 (DERIVED, N2 + D2):** the comparison splits the 4 cells into **2 `same`** (the diagonal `(a,a), (b,b)`) and **2 `differ`** (`(a,b), (b,a)`).
- **D5 (DERIVED):** unordered distinctions: `1` (the single pair `{a, b}`).
- **D6 (DERIVED):** each rock compared against `R` gives the row `(same, differ) = (1, 1)`; both rows are identical.

## 1.2 Boundaries
- **A1 (ASSERTED):** nothing about a rock other than its being one of two differing things is used (no size, place, material, or inner part).
- **E1 (EJECTED as derived):** any count beyond `1, 2, 4` — nothing else follows from the axiom plus N1–N6 at this step.

## Sealed output for Step 2
`R = {a, b}`; the 4-cell comparison table with outcome split `2 same / 2 differ`; `1` unordered distinction; per-rock row `(1, 1)`; notation N1–N6.

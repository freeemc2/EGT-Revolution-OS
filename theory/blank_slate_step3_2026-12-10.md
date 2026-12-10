# Blank-slate Step 3 — Graded Difference: Comparing Comparisons (2026-12-10)

Seal: `blank_slate/step3/SEALED_RULES.md`, SHA-256 `3d205a721e44b78ad90b5e9c5d3cc5f52992749164466cdfce5eebc5e5a41bbd`.
Input: ONLY Steps 1–2 sealed outputs (commits `c880673`, `2b09148`). Target: the Step 2 stall. Verification: `blank_slate/step3/step3_count.py`.

## 3.0 Strip the stall
- **T1 (DERIVED):** core of the stall — a comparison of two *single* things has only 2 outcomes (N6), so any comparison of single things returns a pair (D8).
- **T2 (DERIVED):** the only objects already produced that are *not* single are the 4 cells: each cell is written with two components, and N5 (SUPPLIED at Step 1) already defines cell equality *as* two component comparisons. So comparing cells is not a new rule: it is N2 + N5 applied to objects Step 1 already counted.

## 3.1 Whole-cell comparison (still binary)
- **D14 (DERIVED):** `4 × 4 = 16` ordered cell pairs; whole-cell outcome `same` **4**, `differ` **12**. Binary — does not break the stall alone.

## 3.2 Componentwise reading (breaks the stall, no new axiom)
- **D15 (DERIVED, N5):** each cell pair yields an outcome *pair* in `O × O`; the 4 outcome pairs occur **4 times each**.
- **D16 (DERIVED, N4 + N5):** counting how many components differ gives a **grade** `d ∈ {0, 1, 2}`. Over the 16 pairs: `d = 0`: **4**, `d = 1`: **8**, `d = 2`: **4**. The 12 whole-cell `differ` pairs split as `8 + 4`.
- **D17 (DERIVED):** from every cell the grade row is `(1, 2, 1)` — identical for all 4 cells.
- **D18 (DERIVED):** **3 mutually distinct grade values** (`0, 1, 2`). This is the first count in the derivation with more than two distinct values; it arises from the two rocks without any third rock.
- **D19 (DERIVED):** the grade is unchanged by the exchange `s` applied to both components, and also by `s` applied to one component only.

## 3.3 Stall verdict
- **Stall broken — no SUPPLIED rule needed.** The break uses only N5 (componentwise equality), already SUPPLIED at Step 1 to write comparisons at all.
- **A2 (ASSERTED boundary):** a grade counts differing components; it carries no size, place, or extent.

## Sealed output for Step 4
The 4 cells with grade `d(x, y) ∈ {0,1,2}`; grade distribution `4/8/4`; per-cell row `(1,2,1)`; `O × O` outcome pairs 4 each; `d` invariant under `s` on either or both components; notation N1–N7.

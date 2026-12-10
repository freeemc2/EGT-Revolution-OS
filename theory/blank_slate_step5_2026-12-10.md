# Blank-slate Step 5 — Nesting the Comparison: Doubling Components and the Binomial Rows (2026-12-10)

Seal: `blank_slate/step5/SEALED_RULES.md`, SHA-256 `e5462d56ed68f8a261d8f4d0fa685a535dec7ea3b20a1b3dea48cf2f9feaaf9f`.
Input: ONLY Steps 1–4 sealed outputs (commits `c880673` … `8fec8a7`). Target: the S4 stall. Verification: `blank_slate/step5/step5_count.py`.

## 5.0 Strip the stall
- **T3 (DERIVED):** core of S4 — the 4 cells have only 2 components each, so their grades stop at 2.
- **T4 (DERIVED):** the 16 ordered cell pairs were already produced and counted at Step 3 (D14). Treating them as objects and comparing componentwise is the Step 3 move (N2 + N5) again, on already-produced objects. **No new axiom.**

## 5.1 Level-2 objects: the 16 cell pairs (4 rock components each)
Three readings of the same 256 ordered comparisons, all DERIVED:
| Reading | Grade values | Counts over 256 | Per-object row |
|---|---|---|---|
| whole | 0, 1 | 16, 240 | (1, 15) |
| per cell (2 components) | 0, 1, 2 | 16, 96, 144 | (1, 6, 9) |
| per rock (4 components) | 0 … 4 | 16, 64, 96, 64, 16 | (1, 4, 6, 4, 1) |
- **D27 (DERIVED):** per-rock row `(1,4,6,4,1) = (1,2,1)*(1,2,1)`; per-cell row `(1,6,9) = (1,3)*(1,3)`, where `3 = 2 + 1` is the number of non-zero grades a cell component can take (D17).
- **D28 (DERIVED):** the per-rock reading refines the per-cell reading: joint counts `(0,0)=16, (1,1)=64, (1,2)=32, (2,2)=64, (2,3)=64, (2,4)=16`. One per-cell grade value can hold several per-rock values — **the same pair of objects carries different separation counts depending on which components are read.**
- **D29 (DERIVED):** per-rock grade passes the separation check (0 violations in 4096 triples); grade-1 links **32**, every object has **4**; `V − E + 1 = 17` independent closed paths.

## 5.2 Repeating the move on its own output
- **D30 (DERIVED):** nesting again (ordered pairs of the 16) gives **256** objects with **8** rock components, per-rock row `C(8,k) = 1, 8, 28, 56, 70, 56, 28, 8, 1`, grade-1 links **1024**.
- **D31 (DERIVED, law):** at nesting level `j`, rock components `m = 2^j`, objects `2^m`, per-object row `C(m, k)` (= `(1,1)` combined with itself `m` times), grade-1 links `m · 2^(m−1)`. Checked: `j = 0,1,2,3 → m = 1,2,4,8`, objects `2, 4, 16, 256`, links `1, 4, 32, 1024`.
- **Naming only (ASSERTED, no content):** the grade-1 graph on `2^m` objects is what combinatorics calls the binary hypercube graph `Q_m`; nothing here uses that name.
- **D32 (DERIVED):** nesting reaches only `m ∈ {1, 2, 4, 8, …}` (doubling). Component counts `3, 5, 6, 7` are **not produced** by this move.

## 5.3 Stall verdict
- **S4 stall broken — no SUPPLIED rule needed** (Step 3 move on already-produced objects).
- **S5-stall (DERIVED):** the move is now unbounded (no ceiling on `j`), but every level gives the same pattern (binomial rows, links `m·2^(m−1)`). New counts appear but no new *kind* of relation. Carried to Step 6: what the symmetries of these levels count, and whether nesting remembers anything the grade forgets.

## Sealed output for Step 6
Levels `j = 0…3` with `m = 1,2,4,8`, objects `2^m`, rows `C(m,k)`, links `m·2^(m−1)`; three readings at level 2 with joint table D28; reachable `m` = powers of 2; N1–N8.

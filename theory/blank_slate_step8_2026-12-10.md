# Blank-slate Step 8 — The Two-Group Ceiling and Where Three-Way Difference Appears (2026-12-10)

Seal: `blank_slate/step8/SEALED_RULES.md`, SHA-256 `84ad86aee2430978cc5eca0fba5908089a79462ea53212dd8ccb301615b666e2`.
Input: ONLY Steps 1–7 sealed outputs (commits `c880673` … `8ee9f24`). Target: the S7 stall. Verification: `blank_slate/step8/step8_count.py` (exact integers; exhaustive except where the flip-group transitivity D35 is used to fix one object, stated below).

## 8.0 Strip the ceiling
- **D42 (DERIVED, pigeonhole, exhaustive):** in every object at every level, every triple of positions holds at least two equal rocks — **0 violations** over `4 × 16` (m = 4) and `56 × 256` (m = 8) position-triple checks. Core of the ceiling: only 2 rock values exist (D1).
- **D43 (DERIVED):** splits of `m` positions reachable vs all splits (enumerated exactly):
| `m` | all splits | reachable (≤ 2 groups) | unreachable |
|---|---|---|---|
| 1 | 1 | 1 | 0 |
| 2 | 2 | 2 | 0 |
| 4 | 15 | 8 | **7** |
| 8 | 4140 | 128 | **4012** |
- **EJECTED (as derived):** any rock-level pattern with 3 or more mutually different positions. Getting one requires a third rock, which would be a new axiom — recorded as **SUPPLIED-if-wanted, not adopted**. The rock-level ceiling stands.

## 8.1 Test: do outputs already produced break it?
Grades are written numerals (N4), compared by N2 like any symbol (as in D18). Comparing objects pairwise only (no new notation):
- **D44 (DERIVED):** distinct grade values per level: `3, 5, 9` at `m = 2, 4, 8` (`m + 1`).
- **D45 (DERIVED):** ordered object triples whose three pairwise grades are mutually different: **0** at `m = 2` (grade 0 forces two objects equal, so the other two grades match), **1,536** at `m = 4` (exhaustive over 4096), **8,355,840** at `m = 8` (`256 ×` the count with one object fixed — allowed because the flips act transitively and preserve grades, D35). Smallest example (m = 4): `0000, 0001, 0110` with grades `1, 3, 2`.
- **D46 (DERIVED, exhaustive search with one object fixed by transitivity):** largest set of objects whose pairwise grades are *all* mutually different: **2, 3, 4** at `m = 2, 4, 8`, using grades `{1}`, `{1,2,3}`, `{1,…,6}`.
- **D47 (DERIVED):** **three-way difference first appears at `m = 4`** — not among rocks, but among the separation counts between objects. Two rocks cannot give three mutually different rocks, but by the second nesting they give three mutually different *separations*.

## 8.2 Stall verdict
- **Rock-level ceiling: stands (DERIVED).** Breaking it needs a third rock — SUPPLIED-if-wanted, not taken.
- **Grade-level: broken without any new rule (DERIVED)**, from `m = 4` on, growing to 4 objects with 6 mutually different separations at `m = 8`.
- **Open target (no Step 9 in this run):** the grades are now the richest objects produced (`m + 1` values, unbounded with nesting). Whether comparing *grade patterns* as new components generates further structure was not opened — it would be the next derivation target.

## Sealed output of the 8-step blank-slate run
Two rock values → ≤ 2-group position patterns (`2^(m−1)`; unreachable `0, 0, 7, 4012`); grades with `m + 1` values; triples with 3 mutually different grades `0 / 1,536 / 8,355,840`; largest all-different sets `2 / 3 / 4`; notation N1–N8; no SUPPLIED rule adopted at Steps 3–8.

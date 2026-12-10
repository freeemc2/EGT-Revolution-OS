# Blank-slate Step 7 — Name-Free Content: Only Same/Differ Patterns Survive (2026-12-10)

Seal: `blank_slate/step7/SEALED_RULES.md`, SHA-256 `618b652b923a6b642f54ff01ef4adcb8d82b47f230c4b976818684d0747f87f2`.
Input: ONLY Steps 1–6 sealed outputs (commits `c880673` … `2853f3f`). Target: the S6 stall. Verification: `blank_slate/step7/step7_count.py`.

## 7.0 Strip the stall
- **T6 (DERIVED):** by D12 the names `a`/`b` are a naming choice (N1); every count is unchanged by the global exchange `s` on all components. Discounting names = treating an object and its global-exchange image as one class. This uses only D9/D12; **no new rule.**

## 7.1 Name-discounted classes (exhaustive)
| `m` | objects | classes | class size | fixed points | nested position exchanges also discounted |
|---|---|---|---|---|---|
| 1 | 2 | **1** | 2 | 0 | 1 |
| 2 | 4 | **2** | 2 | 0 | 2 |
| 4 | 16 | **8** | 2 | 0 | 4 |
| 8 | 256 | **128** | 2 | 0 | 13 |
- **D38 (DERIVED):** name-discounted classes = `2^(m−1)`; every class has exactly 2 objects; the global exchange fixes **0** objects at every level.
- **D39 (DERIVED):** **at `m = 1` there is exactly 1 class: a single rock, with names discounted, carries no content at all.** Content first appears at `m = 2`, as exactly 2 classes — `same` and `differ` (D4). The axiom's "differ" is the first name-free fact.
- **D40 (DERIVED):** each class is fixed exactly by its same/differ outcomes between component 1 and each other component (`m − 1` outcomes in `O`, `2^(m−1)` patterns), equivalently by which positions hold the same rock — a split of the `m` positions into **at most 2 groups** (count of such splits = `2^(m−1)`, matched exactly at all four `m`).
- **D41 (DERIVED):** discounting the nested position exchanges too leaves **1, 2, 4, 13** classes. At `m = 4` the 4 classes are `aaaa` (2), `aabb` (2), `abab`-type (4), `aaab`-type (8), told apart by per-cell outcomes and by the two `same,same` cases differing in whether the two cells match. At `m = 8` class sizes: `2×2, 1×4, 1×8, 5×16, 3×32, 1×64` (sum 256).

## 7.2 Stall verdict
- **S6 stall broken — no SUPPLIED rule needed.** Name-free content = the same/differ pattern among components.
- **S7-stall (DERIVED):** every name-free pattern splits the positions into **at most 2 groups**, because only two rocks exist. Patterns with 3 or more mutually different positions never occur. Carried to Step 8 as the derivation target.

## Sealed output for Step 8
Name-free content = splits of `m` positions into ≤ 2 groups (`2^(m−1)` at `m = 1,2,4,8`); 1 class at `m = 1`; global exchange fixed-point-free; position-discounted counts `1, 2, 4, 13`; the S7 two-group ceiling; N1–N8.

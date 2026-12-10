# Blank-slate Step 6 — Symmetry Counts: the Nesting Remembers What the Grade Forgets (2026-12-10)

Seal: `blank_slate/step6/SEALED_RULES.md`, SHA-256 `fff10da2b2d7bbc74552c01f9409d22c4f569f78920891c81d0fcac0ade7cf02`.
Input: ONLY Steps 1–5 sealed outputs (commits `c880673` … `e2e1c42`). Target: the S5 stall. Verification: `blank_slate/step6/step6_count.py` (exhaustive backtracking; exact integers).

## 6.0 Strip the stall
- **T5 (DERIVED):** S5 — every level shows the same grade pattern. Core question: is the per-rock grade *all* the structure, or does the nesting (which components were paired with which) carry extra counts? Test by counting symmetries of each reading; no new rule needed.

## 6.1 Permutations preserving each reading (exhaustive)
| `m` | per-rock grade | per-cell grade | both readings |
|---|---|---|---|
| 1 | 2 | 2 | 2 |
| 2 | 8 | 8 | 8 |
| 4 | **384** | **1152** | **128** |
- **D33 (DERIVED):** at `m = 1, 2, 4` the per-rock count equals `2^m · m!` (2, 8, 384).
- **D34 (DERIVED):** at `m = 4` the two readings have different symmetry counts (384 vs 1152) and only **128** permutations preserve both.

## 6.2 The group the derived operations generate
Generators: `s` on each rock component (D9/D19) and the exchange `t` (N8) at each nesting node.
- **D35 (DERIVED, exhaustive generation):** orders **2, 8, 128, 32768** at `m = 1, 2, 4, 8`, i.e. `2^m × (1, 2, 8, 128)`; the position part is `2^(m−1)` (one exchange per nesting node, `m − 1` nodes, all independent).
- **D36 (DERIVED):** at `m = 4` the generated group (128) **is** the group preserving both readings (every generator preserves both; orders equal).
- **D37 (DERIVED):** index of the generated group inside the per-rock-grade symmetries: **1, 1, 3** at `m = 1, 2, 4`. From `m = 4` on, the per-rock grade alone allows 3 times more relabelings than the nesting does — the grade forgets the pairing pattern `((x,y),(z,w))`; the per-cell reading remembers it.
- **Not verified (ASSERTED, not derived here):** full per-rock symmetry at `m = 8`. If it follows `2^m · m! = 10,321,920`, the index would be **315**; this step did not enumerate it.

## 6.3 Stall verdict
- **S5 stall broken — no SUPPLIED rule needed.** Counting symmetries shows the nesting carries real structure (index 3 at `m = 4`) beyond the binomial grade pattern.
- **S6-stall (DERIVED):** every symmetry counted so far relabels rocks or positions; the two rock names stay interchangeable (D12). What remains open is how much of any object survives once the rock names themselves are discounted. Carried to Step 7.

## Sealed output for Step 7
Symmetry table D33–D37 (`2, 8, 384 / 2, 8, 1152 / 2, 8, 128`; generated `2, 8, 128, 32768`; index `1, 1, 3`); the global exchange `s` on all components belongs to every group; N1–N8.

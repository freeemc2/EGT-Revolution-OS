# Blank-slate Step 2 — The Comparison Reproduces the Axiom; One Non-Trivial Exchange (2026-12-10)

Seal: `blank_slate/step2/SEALED_RULES.md`, SHA-256 `1f7101c49f035fb924a852654b0c1af6daf46ac18423e66a2ad7a976dc6e2e2f`.
Input: ONLY Step 1 sealed output (commit `c880673`). Verification: `blank_slate/step2/step2_count.py`.

## 2.0 New notation
- **N7 (SUPPLIED):** a *substitution* of `R` writes one symbol of `R` in place of each symbol; doing one substitution on the result of another is written `g∘f`. This is bookkeeping for "rename the rocks", not a new property of rocks.

## 2.1 The outcome values
- **D7 (DERIVED, D4):** the table uses exactly **2** outcome values, `O = {same, differ}`, and they differ (cells with each outcome exist).
- **D8 (DERIVED):** comparing `O` with itself gives the same table shape as Step 1: 4 cells, 2 same / 2 differ. **The comparison of two differing things outputs another pair of two differing things** — the axiom recurs in its own outcomes.

## 2.2 Substitutions that leave the table unchanged
- **D9 (DERIVED, N7):** of the `2² = 4` substitutions of `R`, exactly **2** leave every cell's outcome unchanged: identity `id` and the exchange `s: a ↔ b`. The two collapsing substitutions (`a,b ↦ a` and `a,b ↦ b`) are EJECTED because they turn `differ` into `same`.
- **D10 (DERIVED):** `s` fixes **0** rocks; `s∘s = id`. The set `G = {id, s}` is closed under `∘` (2 elements, order 2).
- **D11 (DERIVED):** `O` likewise has exactly 2 of 4 substitutions preserving its table.
- **D12 (DERIVED):** **the axiom gives no way to tell `a` from `b` other than that they differ** — every count is unchanged under `s` (D9). Which rock is called `a` is a naming choice (SUPPLIED by N1), not content.

## 2.3 How the exchange acts on the 4 cells
- **D13 (DERIVED):** `G` splits the 4 cells into **2 orbits of size 2**: `{(a,a), (b,b)}` and `{(a,b), (b,a)}`. These coincide exactly with the 2 outcome classes of D4. **Outcome classes = exchange orbits.**

## 2.4 Ceiling observed
- **S2-stall (DERIVED):** every object produced so far — `R`, `O`, `G` — is a 2-element collection of differing things with exactly one non-trivial table-preserving exchange. Comparing any of them yields only `same/differ` again. The only number above 2 produced is 4 (the cell count). This is carried to Step 3 as the derivation target.

## Sealed output for Step 3
`R`, `O`, `G` (each size 2, each a differing pair); 4 cells with componentwise equality (N5); outcome classes = `G`-orbits (2 × 2); the stall "everything compared is again a pair"; notation N1–N7.

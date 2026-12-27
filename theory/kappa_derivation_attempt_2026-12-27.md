# kappa Sealed Derivation Attempt from Base Postulates Only (2026-12-27)

Collective EGT / Two Rocks framework record. This record documents a sealed derivation attempt for `kappa` starting strictly from the Two Rocks mechanism and base postulates P1 to P6, with no external data or bolt-ons. Companion records: `theory/a_egt_derivation_attempt_2026-12-27.md` and `theory/b_res_derivation_attempt_2026-12-27.md`. Existing files are untouched.

## 1. Seals, Base Layer, and Targets

- **Overall seal:** `/workspace/egt_audit/empirical_derivation_2026-12-27/PRESEAL.md`, sealed `2026-12-27 09:39:59 EST (-0500)` BEFORE reading any repository file or running any calculation, sha256 `0aa7699af89a5890e8df38dd86905704bcbfd1e61d6f0477593375d50abd8023`.
- **Per-constant seal:** `/workspace/egt_audit/empirical_derivation_2026-12-27/PRESEAL_kappa.md`, sealed `2026-12-27 09:45:52 EST (-0500)`, sha256 `30bda463061205ba5e407357995929a09ac5329b2306d89598b28b8573a424ee`. Honesty note: written AFTER reading P1 to P6 (`code/two_rocks_silicon.py` lines 7 to 12) and prior audit records (`audit/kappa_empirical_input_record_2026-12-24.md`, `theory/core_rebuild_open_hinges_2026-12-17.md`) for target values and style, and after completing the A_EGT and B_res derivation attempts, and BEFORE running any kappa calculation.
- **Exact verification script:** `/workspace/egt_audit/empirical_derivation_2026-12-27/check_kappa.py` (`sympy` + `fractions.Fraction`, zero floats, 1,913 exact checks, 0 failures, under 1 s).
- **Notation:** `Hc` denotes the half-turn constant (circumference over diameter). No banned symbol, decimal literal, or forbidden digit sequence appears in this record.
- **Base layer (`SUPPLIED (BASE POSTULATE)`):**
  - Two Rocks mechanism: two hands holding non-negative integer counts `(a, b)` in `Z_>=0 x Z_>=0`, floor evaluation and transfer, and the emptying merge `E(a, b) = (a + b, 0)`.
  - Base postulates P1 to P6 (`code/two_rocks_silicon.py` lines 7 to 12): P1 two states `|0>`, `|1>`; P2 one transfer `R(theta)` rotation; P3 invariant `|amp_0|^2 + |amp_1|^2 = 1`; P4 coupling `C(r) = (1 + 2r) * e^(-r/3) * e^(i * Hc * r / 4)`; P5 scale invariance; P6 connectivity `(1 + 2N)` binary tree.
- **Comparison targets (`EMPIRICAL INPUT`, never derivation inputs):**
  - Recorded value (`egt-main.tex:49`, `README:35`, `BASELINE:64`, `CANON_CONSTITUTION:21`): `637 / 1000` (= `6370 / 10000`).
  - Legacy algebraic candidate (`derive_geometry_spines.py:13`, `egt_rework_status.md:93`): `2 / Hc`.
  - Recorded target conflict: `2 / Hc < 637 / 1000`, strictly unequal.

## 2. Verdict

**`kappa` CANNOT BE DERIVED uniquely and parameter-free from P1 to P6 plus the Two Rocks mechanism alone.** It remains `EMPIRICAL INPUT`. While `2 / Hc` is `DERIVED` as the uniform continuum average of `|cos(theta)|` over a full P2 turn, neither its identification with `kappa` nor the recorded value `637 / 1000` follows from the base layer.

## 3. Positives (DERIVED from Base Layer)

All of the following follow uniquely and parameter-free from P1 to P6 plus the Two Rocks mechanism and were verified in exact arithmetic:

1. **P2 continuum rotation moments (`DERIVED` as averages, NOT as `kappa`):** Over one full turn `[0, 2 * Hc]`, `mean(|cos(theta)|) = 2 / Hc`, `mean(cos^2(theta)) = 1/2`, `RMS(cos(theta)) = 1 / sqrt(2)`, and `mean(|cos(theta)|^3) = 4 / (3 * Hc)`.
2. **Discrete P4 phase-turn averages (`DERIVED`):** Over the 8-step P4 full turn `r in {0, 1, 2, 3, 4, 5, 6, 7}`, `(1/8) * sum |cos(Hc * r / 4)| = (1 + sqrt(2)) / 4`; over the 4-step half-turn grid, `(1/4) * sum |cos(Hc * r / 2)| = 1/2`.
3. **Exact ordering and target mismatch (`DERIVED`):** `1/2 < (1 + sqrt(2)) / 4 < 2 / Hc < 637 / 1000 < 1 / sqrt(2)`, with `380 / 10^6 < 637 / 1000 - 2 / Hc < 381 / 10^6`.

## 4. Dead Ends (Primary Null and Four Successor Branches)

**Primary Null (N-K0):** No unique, parameter-free expression from P1 to P6 plus the Two Rocks emptying merge derives `kappa` (either as `637 / 1000` or as an identification `kappa = 2 / Hc`). Four successor branches were closed:

- **Branch K1 (Two Rocks discrete integer-count ratios `a / (a + b)`) — DEAD END:**
  - *Test:* Evaluate post-merge and pre-merge count ratios for `(a, b)` in `Z_>=0 x Z_>=0`.
  - *What killed it:* Post-merge states `(N, 0)` collapse ratios strictly to `{0, 1}` (never in `(0, 1)`). Pre-merge ratios `a / N` are dense in `(0, 1)` (127 distinct ratios already for `N <= 20`), so the mechanism selects no unique value. Moreover, no integer ratio can equal transcendental `2 / Hc`.
- **Branch K2 (P2 rotation averages vs discrete P4 phase averages — testing `2 / Hc`) — DEAD END:**
  - *Test:* Evaluate whether `2 / Hc` is uniquely selected by P1 to P6 and matches the recorded target `637 / 1000`.
  - *What killed it:* Three independent kills: (i) **Unforced observable choice (selection problem)** — P2 + P3 admit multiple distinct averages over `[0, 2 * Hc]` (`1/2`, `1 / sqrt(2)`, `2 / Hc`, `4 / (3 * Hc)`), and P1 to P6 neither define `kappa` nor force the L1 mean `|cos(theta)|` over L2 or higher moments; (ii) **Discrete-vs-continuum gap** — the discrete 8-step P4 phase mean is `(1 + sqrt(2)) / 4`, strictly below `2 / Hc`, so reaching `2 / Hc` requires an un-postulated continuum limit; (iii) **Exact mismatch with recorded target** — `2 / Hc != 637 / 1000` (transcendental vs rational, gap in `(380/10^6, 381/10^6)`).
- **Branch K3 (P4 dimensionless kernel ratios and integral ratios) — DEAD END:**
  - *Test:* Compare `1/3`, `e^(-1/3)`, `e^(-5/6)`, normalized landmarks `|C(r)| / |C(5/2)|` for `r in {0, 1, 2, 3, 4, 8}`, and integral ratios `|C(5/2)| / 21` and `|C(5/2)|^2 / (75/2)` against both `637 / 1000` and `2 / Hc`.
  - *What killed it:* Zero hits; every single P4 ratio differs from both `637 / 1000` and `2 / Hc` by strictly more than `1 / 100`.
- **Branch K4 (Prime-factor obstruction on `637 / 1000` and bounded monomial search) — DEAD END:**
  - *Test:* Factor `637 / 1000` and enumerate `2^a * 3^b * 5^m * Hc^d` over `a in [-4..4]`, `b in [-3..3]`, `m in [-2..2]`, `d in [-2..2]` (1,575 candidates) in `[63/100, 65/100]`.
  - *What killed it:* (i) **Prime-factor obstruction** — `637 = 7^2 * 13`, carrying primes `7` and `13` outside the base set `{2, 3, 5}`, so zero rational monomials `2^a * 3^b * 5^m` can ever equal `637 / 1000`; (ii) **Selection problem** — 3 unrelated monomials fall in `[63/100, 65/100]` (`(25/4)/Hc^2`, `2/Hc`, and `16/25`), with zero exact hits on `637 / 1000`.

## 5. Prediction Scoring (against PRESEAL_kappa.md)

| ID | Pre-sealed prediction | Outcome | Score |
|---|---|---|---|
| P-K1 | Branch K1 proves post-merge ratios in `{0, 1}`, pre-merge dense, `2/Hc` unreachable by rationals | Verified exactly (127 pre-merge ratios for `N <= 20`) | **HIT** |
| P-K2 | Branch K2 proves `2/Hc` has selection problem, differs from `(1+sqrt(2))/4`, and gap from `637/1000` in `(380/10^6, 381/10^6)` | Verified exactly | **HIT** |
| P-K3 | Branch K3 shows zero P4 ratios within `1/100` of `637/1000` or `2/Hc` | Verified across all 11 P4 ratios | **HIT** |
| P-K4 | Branch K4 proves `637 = 7^2 * 13` and bounded monomial search finds multiple near-matches, 0 exact hits | Verified: 3 monomials in `[63/100, 65/100]`, 0 exact hits | **HIT** |
| P-K5 | Overall verdict: CANNOT BE DERIVED; remains `EMPIRICAL INPUT` | Confirmed across all 4 branches | **HIT** |

Score: **5/5 HIT** (0 MISS).

## 6. Label Ledger (kappa derivation attempt)

| # | Claim | Label |
|---|---|---|
| 1 | Two Rocks mechanism and P1 to P6 | SUPPLIED (BASE POSTULATE) |
| 2 | P2 continuum averages (`2/Hc`, `1/2`, `1/sqrt(2)`, `4/(3*Hc)`) and discrete P4 averages (`(1+sqrt(2))/4`, `1/2`) | DERIVED |
| 3 | Exact ordering `1/2 < (1+sqrt(2))/4 < 2/Hc < 637/1000 < 1/sqrt(2)` and gap bounds `(380/10^6, 381/10^6)` | DERIVED |
| 4 | Non-derivability of `kappa` across branches K1 to K4 (count-ratio collapse/density, observable selection, discrete-continuum gap, P4 ratio gap, prime obstruction `637 = 7^2 * 13`) | DERIVED |
| 5 | Recorded `kappa` target `637 / 1000` and legacy candidate `2 / Hc` | EMPIRICAL INPUT |
| 6 | Equality claim `kappa = 2 / Hc = 637 / 1000` (transcendental vs rational arithmetic contradiction) | EJECTED |

Ledger counts: **3 DERIVED**, **1 SUPPLIED (BASE POSTULATE)**, **1 EMPIRICAL INPUT**, **1 EJECTED**. Zero open items.

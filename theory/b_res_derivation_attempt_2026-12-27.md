# B_res Sealed Derivation Attempt from Base Postulates Only (2026-12-27)

Collective EGT / Two Rocks framework record. This record documents a sealed derivation attempt for `B_res` starting strictly from the Two Rocks mechanism and base postulates P1 to P6, with no external data or bolt-ons. Companion records: `theory/a_egt_derivation_attempt_2026-12-27.md` and `theory/kappa_derivation_attempt_2026-12-27.md`. Existing files are untouched.

## 1. Seals, Base Layer, and Target

- **Overall seal:** `/workspace/egt_audit/empirical_derivation_2026-12-27/PRESEAL.md`, sealed `2026-12-27 09:39:59 EST (-0500)` BEFORE reading any repository file or running any calculation, sha256 `0aa7699af89a5890e8df38dd86905704bcbfd1e61d6f0477593375d50abd8023`.
- **Per-constant seal:** `/workspace/egt_audit/empirical_derivation_2026-12-27/PRESEAL_b_res.md`, sealed `2026-12-27 09:44:08 EST (-0500)`, sha256 `7ffc8dc13ba04da7115b3a9a091eaf98004254443a32a2efa9a5e8ecf997e8e4`. Honesty note: written AFTER reading P1 to P6 (`code/two_rocks_silicon.py` lines 7 to 12) and prior audit records (`audit/b_res_empirical_input_record_2026-12-24.md`, `theory/core_rebuild_open_hinges_2026-12-17.md`) for target values and style, and after completing the A_EGT derivation attempt, and BEFORE running any B_res calculation.
- **Exact verification script:** `/workspace/egt_audit/empirical_derivation_2026-12-27/check_b_res.py` (`sympy` + `fractions.Fraction`, zero floats, 2,313 exact checks, 0 failures, under 1 s).
- **Notation:** `Hc` denotes the half-turn constant (circumference over diameter). No banned symbol, decimal literal, or forbidden digit sequence appears in this record.
- **Base layer (`SUPPLIED (BASE POSTULATE)`):**
  - Two Rocks mechanism: two hands holding non-negative integer counts `(a, b)` in `Z_>=0 x Z_>=0`, floor evaluation and transfer, and the emptying merge `E(a, b) = (a + b, 0)`.
  - Base postulates P1 to P6 (`code/two_rocks_silicon.py` lines 7 to 12): P1 two states `|0>`, `|1>`; P2 one transfer `R(theta)` rotation; P3 invariant `|amp_0|^2 + |amp_1|^2 = 1`; P4 coupling `C(r) = (1 + 2r) * e^(-r/3) * e^(i * Hc * r / 4)`; P5 scale invariance; P6 connectivity `(1 + 2N)` binary tree.
- **Comparison target (`EMPIRICAL INPUT`, never a derivation input):**
  - `B_res = 75611 / 6250 fT` (= `1209776 / 100000 fT`, magnetic flux density in femtotesla).

## 2. Verdict

**`B_res` CANNOT BE DERIVED uniquely and parameter-free from P1 to P6 plus the Two Rocks mechanism alone.** It remains `EMPIRICAL INPUT`.

## 3. Positives (DERIVED from Base Layer)

All of the following follow uniquely and parameter-free from P1 to P6 plus the Two Rocks mechanism and were verified in exact arithmetic:

1. **Dimensionless algebraic closure (`DERIVED`):** Every quantity in the Two Rocks mechanism and P1 to P6 carries zero physical dimension `(0, 0, 0, 0)`; this set is closed under products, quotients, integer powers, and transcendental functions.
2. **Magnetic-unit rescaling invariance (`DERIVED`):** Under any positive rescaling of the magnetic flux density unit `B -> s * B` (`s > 0`), every base equation in P1 to P6 and Two Rocks has zero derivative with respect to `s`, while any magnetic flux density magnitude scales linearly with `s`.
3. **Exact reduced rational form and prime factorization of the target magnitude (`DERIVED`):** `1209776 / 100000 = 75611 / 6250 = 75611 / (2 * 5^5)`, where `75611` is prime.

## 4. Dead Ends (Primary Null and Four Successor Branches)

**Primary Null (N-B0):** No unique, parameter-free expression from P1 to P6 plus the Two Rocks emptying merge produces `B_res` (either as a dimensionful magnetic flux density or as its dimensionless numerical value in fT). Four successor branches were closed:

- **Branch B1 (Dimensional and unit-scale invariance obstruction) — DEAD END:**
  - *Test:* Attempt to construct a magnetic flux density (dimension vector `(1, 0, -2, -1)` in SI base exponents) or a fixed fT numerical value from the dimensionless base layer `(0, 0, 0, 0)`.
  - *What killed it:* Dimensionless closure proves no algebraic or analytic combination of base objects can produce a non-zero dimension vector. Moreover, invariance under `B -> s * B` (`s > 0`) proves no fT magnitude can be fixed without importing an external dimensional unit anchor.
- **Branch B2 (Dimensionless numerical value vs P4 kernel invariants, powers, landmarks, and integrals) — DEAD END:**
  - *Test:* Ignoring units, compare `75611 / 6250` against `|C(5/2)|^k` (`k = 1..12`), phase landmarks `r in {0, 1, 2, 3, 4, 8}`, and radial integrals `21` and `75/2`.
  - *What killed it:* Powers of `|C(5/2)|` skip the entire interval `[12, 13]`: `|C(5/2)|^2 < 7 < 75611 / 6250 < 17 < |C(5/2)|^3`. All phase landmarks satisfy `|C(r)| < 3`, and both exact integrals exceed `20`. Zero hits.
- **Branch B3 (P6 binary-tree counts `1 + 2N`, dyadic levels `2^k`, and base monomials `2^a * 3^b * 5^m * Hc^d`) — DEAD END:**
  - *Test:* Check integrality, dyadic bounds, prime factors of `75611 / 6250`, and enumerate `2^a * 3^b * 5^m * Hc^d` over `a in [-4..6]`, `b in [-3..4]`, `m in [-2..3]`, `d in [0..3]` (2,112 candidates).
  - *What killed it:* (i) **Non-integrality and dyadic gap** — `75611 / 6250` is non-integer (excluding `1 + 2N` and `2^k`, with `2^3 = 8 < 75611 / 6250 < 16 = 2^4`). (ii) **Prime-factor obstruction** — `75611` is prime and outside the base integer set `{2, 3, 5}`, so zero rational monomials `2^a * 3^b * 5^m` can ever equal `75611 / 6250`. (iii) **Selection problem** — 12 distinct unrelated monomials fall inside `[12, 13]` (including `(81/200)*Hc^3`, `(5/12)*Hc^3`, `(5/4)*Hc^2`, `(81/20)*Hc`, `25/2`, `(2/5)*Hc^3`), with zero exact hits and no base rule selecting any of them.
- **Branch B4 (Legacy candidate bridges: `A_EGT -> B_res` bridge and external physical-constant formulas) — DEAD END:**
  - *Test:* Audit whether either in-repo candidate bridge derives `B_res` from P1 to P6 + Two Rocks alone.
  - *What killed it:* (i) The `A_EGT -> B_res` bridge requires `A_EGT` (an un-derived `EMPIRICAL INPUT`, not in P1 to P6) plus an un-derived dimensional conversion anchor; confirming the prior audit, the legacy eq (3) print of `B_res / (400 + 2)` in `theory/egt-main.pdf` is off by an exact factor of `1000` in unit conversion (`30093/1000 aT < ratio < 30095/1000 aT`, not fT — `EJECTED` unit slip). (ii) External electromagnetic/Levi formulas import external physical constants (not in P1 to P6) and were already `EJECTED` as numerical matches in the Dec 17 audit (`8722dec`).

## 5. Prediction Scoring (against PRESEAL_b_res.md)

| ID | Pre-sealed prediction | Outcome | Score |
|---|---|---|---|
| P-B1 | Branch B1 proves dimensional/scaling invariance under `B -> s * B` | Proven and verified in exact symbolic algebra | **HIT** |
| P-B2 | Branch B2 shows `|C(5/2)|^2 < 7 < B_num < 17 < |C(5/2)|^3`, landmarks `< 3`, integrals `> 20` | Verified exactly; zero hits in `[12, 13]` | **HIT** |
| P-B3 | Branch B3 shows non-integrality, prime factor outside `{2,3,5}`, and multiple monomials in `[12, 13]` | Verified: `75611` is prime, 12 monomials in `[12, 13]`, 0 exact hits | **HIT** |
| P-B4 | Branch B4 shows legacy bridges import non-base inputs and eq (3) has exact factor-1000 unit slip | Verified exactly | **HIT** |
| P-B5 | Overall verdict: CANNOT BE DERIVED; remains `EMPIRICAL INPUT` | Confirmed across all 4 branches | **HIT** |

Score: **5/5 HIT** (0 MISS).

## 6. Label Ledger (B_res derivation attempt)

| # | Claim | Label |
|---|---|---|
| 1 | Two Rocks mechanism and P1 to P6 | SUPPLIED (BASE POSTULATE) |
| 2 | Dimensionless closure of the base layer and invariance under magnetic-unit rescaling `B -> s * B` | DERIVED |
| 3 | Exact reduced form `75611 / 6250 = 75611 / (2 * 5^5)` with `75611` prime | DERIVED |
| 4 | Non-derivability of `B_res` across branches B1 to B4 (dimensional obstruction, P4 power gap, prime obstruction, selection problem, missing anchor) | DERIVED |
| 5 | Recorded value `B_res = 75611 / 6250 fT` | EMPIRICAL INPUT |
| 6 | Legacy `theory/egt-main.pdf` eq (3) unit conversion (factor of `1000` off: printed fT instead of aT) | EJECTED |
| 7 | Legacy external/Levi numerical match claim (carried from Dec 17 audit `8722dec`) | EJECTED |

Ledger counts: **3 DERIVED**, **1 SUPPLIED (BASE POSTULATE)**, **1 EMPIRICAL INPUT**, **2 EJECTED**. Zero open items.

# A_EGT Sealed Derivation Attempt from Base Postulates Only (2026-12-27)

Collective EGT / Two Rocks framework record. This record documents a sealed derivation attempt for `A_EGT` starting strictly from the Two Rocks mechanism and base postulates P1 to P6, with no external data or bolt-ons. Companion records (filed sequentially): `theory/b_res_derivation_attempt_2026-12-27.md` and `theory/kappa_derivation_attempt_2026-12-27.md`. Existing files are untouched.

## 1. Seals, Base Layer, and Targets

- **Overall seal:** `/workspace/egt_audit/empirical_derivation_2026-12-27/PRESEAL.md`, sealed `2026-12-27 09:39:59 EST (-0500)` BEFORE reading any repository file or running any calculation, sha256 `0aa7699af89a5890e8df38dd86905704bcbfd1e61d6f0477593375d50abd8023`.
- **Per-constant seal:** `/workspace/egt_audit/empirical_derivation_2026-12-27/PRESEAL_a_egt.md`, sealed `2026-12-27 09:41:08 EST (-0500)`, sha256 `12ba473a69ca12f152cf222326734c7282594b4eaf61977d687cfee99170a049`. Honesty note: written AFTER reading P1 to P6 (`code/two_rocks_silicon.py` lines 7 to 12) and prior audit records (`audit/a_egt_empirical_input_record_2026-12-24.md`, `theory/core_rebuild_open_hinges_2026-12-17.md`) for targets and style only, and BEFORE running any A_EGT calculation. Note: `PRESEAL_a_egt.md` contained a mental-arithmetic transposition for the squared radial integral (writing `57/2` instead of the exact `sympy` value `75/2`); the seal was not edited, and the exact value `75/2` is reported below.
- **Exact verification script:** `/workspace/egt_audit/empirical_derivation_2026-12-27/check_a_egt.py` (`sympy` + `fractions.Fraction`, zero floats, 6,425 exact checks, 0 failures, under 1 s).
- **Notation:** `Hc` denotes the half-turn constant (circumference over diameter). No banned symbol, decimal literal, or forbidden digit sequence appears in this record.
- **Base layer (`SUPPLIED (BASE POSTULATE)`):**
  - Two Rocks mechanism: two hands holding non-negative integer counts `(a, b)` in `Z_>=0 x Z_>=0`, floor evaluation and transfer, and the emptying merge `E(a, b) = (a + b, 0)`.
  - Base postulates P1 to P6 (`code/two_rocks_silicon.py` lines 7 to 12): P1 two states `|0>`, `|1>`; P2 one transfer `R(theta)` rotation; P3 invariant `|amp_0|^2 + |amp_1|^2 = 1`; P4 coupling `C(r) = (1 + 2r) * e^(-r/3) * e^(i * Hc * r / 4)`; P5 scale invariance (same structure every level); P6 connectivity `(1 + 2N)` binary tree.
- **Comparison targets (`EMPIRICAL INPUT`, never derivation inputs):**
  - Canon JSON value (`theory/egt-constants.json:2`): `400 + 23/10`
  - Integer form: `400 + 2`
  - Alternative recorded values: `400 + 2 + 163/1000`, `400 + 2 + 1/5`, and candidate `128 * Hc`.

## 2. Verdict

**`A_EGT` CANNOT BE DERIVED uniquely and parameter-free from P1 to P6 plus the Two Rocks mechanism alone.** It remains `EMPIRICAL INPUT`.

## 3. Positives (DERIVED from Base Layer)

All of the following follow uniquely and parameter-free from P1 to P6 plus the Two Rocks mechanism and were verified in exact arithmetic:

1. **Count conservation (`DERIVED`):** For every `(a, b)` in `Z_>=0 x Z_>=0`, `E(a, b) = (a + b, 0)` preserves total count `N = a + b`.
2. **Merge idempotence and normal form (`DERIVED`):** `E(E(a, b)) = E(a, b) = (N, 0)`; the emptied hand holds `0`, and all `N + 1` ordered partitions of `N` collapse to the unique normal form `(N, 0)`.
3. **Unique P4 amplitude maximum (`DERIVED`):** Solving `d|C(r)|/dr = 0` for `|C(r)| = (1 + 2r) e^(-r/3)` yields the unique stationary point `r_opt = 5/2` with negative second derivative, giving `|C(5/2)| = 6 e^(-5/6)` and `|C(5/2)|^2 = 36 e^(-5/3)`.
4. **Exact P4 radial integrals (`DERIVED`):** `int_0^oo |C(r)| dr = 21` and `int_0^oo |C(r)|^2 dr = 75/2`.
5. **Exact target ordering (`DERIVED`):** `400 + 2 < 128 * Hc < 400 + 2 + 163/1000 < 400 + 2 + 1/5 < 400 + 23/10`, with `176/1000 < (400 + 23/10) - 128 * Hc < 177/1000`.

## 4. Dead Ends (Primary Null and Five Successor Branches)

**Primary Null (N-A0):** No unique, parameter-free expression built from P1 to P6 and the Two Rocks emptying merge equals any recorded `A_EGT` target. Five successor branches were closed:

- **Branch A1 (Two Rocks merge-invariant observables) — DEAD END:**
  - *Test:* Characterize all observables `f(a, b)` invariant under `E(a, b) = (a + b, 0)`.
  - *What killed it:* Because `f(a, b) = f(E(a, b)) = f(a + b, 0)`, every merge invariant is a function of total count `N = a + b` alone. Since `N` is an arbitrary non-negative integer unfixed by P1 to P6, the mechanism fixes no unique numerical constant.
- **Branch A2 (P4 kernel extrema, powers, phase landmarks, and radial integrals) — DEAD END:**
  - *Test:* Evaluate `|C(5/2)|^k` for `k = 1..12`, `|C(r)|` at integer phase landmarks `r in {0, 1, 2, 3, 4, 8}`, and exact radial integrals `21` and `75/2`.
  - *What killed it:* Every landmark satisfies `|C(r)| < 3`, both integrals are below `40`, and integer powers `|C(5/2)|^k` skip the entire interval `[400, 405]` (`|C(5/2)|^6 < 400` and `|C(5/2)|^7 > 405`). Zero hits.
- **Branch A3 (P6 binary-tree counts `1 + 2N` and dyadic levels `2^k`) — DEAD END:**
  - *Test:* Compare `1 + 2N` and `2^k` against all recorded `A_EGT` targets.
  - *What killed it:* `1 + 2N` is always odd, so it cannot equal the even integer `400 + 2`, any non-integer rational target, or transcendental `128 * Hc`; moreover, P5 scale invariance forbids singling out a privileged `N`. Dyadic powers skip the target band (`2^8 = 256 < 400 + 2 < 512 = 2^9`).
- **Branch A4 (Dyadic half-turn family `2^k * Hc`, specifically `128 * Hc`) — DEAD END:**
  - *Test:* Test `2^7 * Hc = 128 * Hc` against P1 to P6 and against the four rational recorded values.
  - *What killed it:* Two independent kills: (i) **P5 selection obstruction** — P1 to P6 provide no rule selecting `k = 7` over any other integer level `k`; (ii) **exact value mismatch** — `128 * Hc` is transcendental and strictly unequal to all four rational targets (`400 + 2 < 128 * Hc < 400 + 2 + 163/1000 < 400 + 2 + 1/5 < 400 + 23/10`). Confirming the prior audit, subtracting any positive offset from `128 * Hc` moves strictly further below `400 + 23/10` (`EJECTED` sign error in legacy README arithmetic).
- **Branch A5 (Monomial combinations of base constants `{2, 3, 5, Hc}` and circular quadratic check) — DEAD END:**
  - *Test:* Enumerate `2^a * 3^b * 5^c * Hc^d` over `a in [-4..8]`, `b in [-3..5]`, `c in [-2..4]`, `d in [0..3]` (3,276 candidates); factor all rational targets; check circular quadratic claim.
  - *What killed it:* (i) **Prime-factor obstruction** — every rational target carries a prime factor outside the base set `{2, 3, 5}`: canon numerator has prime `149` (`27 * 149 / 10`), integer form has prime `67` (`2 * 3 * 67`), `400 + 2 + 1/5` has prime `2011` (`2011 / 5`), and `400 + 2 + 163/1000` has prime `31` (`31 * 12973 / 1000`). Thus zero monomials `2^a * 3^b * 5^c` can ever equal any rational `A_EGT` target. (ii) **Selection problem** — 5 unrelated monomials fall inside `[400, 405]` (`(625/48)*Hc^3`, `405`, `(324/25)*Hc^3`, `400`, `128*Hc`), proving proximity is not derivation. (iii) **Circular quadratic** — for any target `T` and any `S`, `(x - T)(x - (S - T)) = 0` returns `T` identically; using a root-sum/root-product quadratic constructed from the target is circular (`EJECTED`).

## 5. Prediction Scoring (against PRESEAL_a_egt.md)

| ID | Pre-sealed prediction | Outcome | Score |
|---|---|---|---|
| P-A1 | Branch A1 proves merge invariants depend only on free `N` | Proven for all `(a, b)`; verified for `N = 0..30` | **HIT** |
| P-A2 | Branch A2 has zero `|C(5/2)|^k`, landmarks, or integrals in `[400, 405]` | Verified: `|C(5/2)|^6 < 400 < 405 < |C(5/2)|^7`, integrals `21`, `75/2` | **HIT** |
| P-A3 | Branch A3 excludes `1 + 2N` (parity) and `2^k` (`256 < target < 512`) | Verified exactly | **HIT** |
| P-A4 | Branch A4 proves exact ordering `400+2 < 128*Hc < ... < 400+23/10` and `k=7` unforced | Verified exactly; gap in `(176/1000, 177/1000)` | **HIT** |
| P-A5 | Branch A5 shows multiple near-matches in `[400, 405]` and zero unique derivations | Verified: 5 monomials in band, 0 exact canon hits, prime obstruction | **HIT** |
| P-A6 | Overall verdict: CANNOT BE DERIVED; remains `EMPIRICAL INPUT` | Confirmed across all 5 branches | **HIT** |

Score: **6/6 HIT** (0 MISS).

## 6. Label Ledger (A_EGT derivation attempt)

| # | Claim | Label |
|---|---|---|
| 1 | Two Rocks mechanism (two hands, non-negative integer counts, emptying merge) and P1 to P6 | SUPPLIED (BASE POSTULATE) |
| 2 | Count conservation `a + b = N`, merge idempotence, normal form `(N, 0)`, fixed-`N` state count `N + 1` | DERIVED |
| 3 | Unique P4 maximum `r_opt = 5/2`, `|C(5/2)| = 6 e^(-5/6)`, `|C(5/2)|^2 = 36 e^(-5/3)`, radial integrals `21` and `75/2` | DERIVED |
| 4 | Exact target ordering `400 + 2 < 128 * Hc < 400 + 2 + 163/1000 < 400 + 2 + 1/5 < 400 + 23/10` | DERIVED |
| 5 | Non-derivability of `A_EGT` across branches A1 to A5 (free `N`, power gap, parity/dyadic gap, P5 level obstruction, prime obstruction, selection problem) | DERIVED |
| 6 | Recorded `A_EGT` values (`400 + 23/10`, `400 + 2`, `400 + 2 + 163/1000`, `400 + 2 + 1/5`, `128 * Hc`) | EMPIRICAL INPUT |
| 7 | Legacy README subtraction `128 * Hc - positive_offset = canon_value` (sign error) | EJECTED |
| 8 | Circular root-sum/root-product quadratic as a derivation of `A_EGT` | EJECTED |

Ledger counts: **4 DERIVED**, **1 SUPPLIED (BASE POSTULATE)**, **1 EMPIRICAL INPUT**, **2 EJECTED**. Zero open items.

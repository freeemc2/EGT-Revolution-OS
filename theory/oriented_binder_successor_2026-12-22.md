# Oriented-Binder Successor Branch (t141u, 2026-12-22)

Collective EGT / Two Rocks framework record. Exact math only (integers, `fractions.Fraction`, `sympy`; zero floating-point arithmetic). Local commit only; nothing pushed.

- **Pre-seal:** `/workspace/egt_audit/oriented_binder_successor_2026-12-22/PRESEAL.md`, sealed `2026-12-22 06:02:54 EST`, sha256 `a85839df6c1ecdc384d76c6b88e180a335b476cfaf934f841bf5c986518b5bf3` (written before reading any repo file or running code; unedited).
- **Verifier:** `/workspace/egt_audit/oriented_binder_successor_2026-12-22/oriented_binder_successor_check.py` (sha256 `21a04bdb89b0bada1609149eee193eb0309f01b393ef487bd665d3ef1f5913c5`).
- **Run log:** `/workspace/egt_audit/oriented_binder_successor_2026-12-22/run.log` (sha256 `f6e2852cafff73605061639a18fef08f99eac60b05e620ee9e4166c7168475e2`). **25,372 exact checks, 0 failures.**
- **Baselines audited:** binder as simultaneity (`30e765c`), magnetic orientation gap (`db3e0a1`), return-path seal (`e2bf3cb`), large-body threshold (`b5f9533`), oriented binder (`30cfd5b`), layered rebuild (`898cec2`), sphere-collision contact (`464632c`).
- **Conservative ambiguity rule:** The Two Rocks mechanism (two hands holding non-negative integer counts plus the emptying merge) and the six base postulates (`P1` through `P6` in `code/two_rocks_silicon.py`, lines 7 to 12) are `SUPPLIED (BASE POSTULATE)`. Every added spatial vector assignment, lock form, or lattice weighting is flagged `SUPPLIED (INTERNAL EXTRA)`. No external physics framework is used as ground truth.

## 0. Audit of Mid-Flight State

No partial, uncommitted, or newer oriented-binder artifact exists on disk past `theory/oriented_binder_2026-12-17.md` (`30cfd5b`). What remained unclosed after `30cfd5b` was:
1. `30cfd5b` assumed the oriented-lock primitive `S3` (`u1 dot u2` weighting along shared-hand chains) as `SUPPLIED` on a supplied `Z^3` lattice (`S1`) with equal-axis weighting (`S4`), rather than testing whether the Two Rocks + `P1` through `P6` floor derives `S3` or the reversal-odd feel without handouts.
2. `30cfd5b` did not test Check (1) (stacked-lock roundness or closed shells without a supplied degree-two coupling) or Check (3) (large-body contact thresholds near `A_EGT`), and tested only closed loop-to-loop `1/R^3` decay for Check (2).

## 1. Core Verdict: Reversal-Odd Directional Feel

- **Conditional on supplied oriented lock (`DERIVED` given `X1`–`X4`):** Given two directed spatial transfer unit vectors `u1, u2` and an oriented lock carrying `u1 dot u2` (or any odd function of `u1 dot u2`), reversing either transfer (`u1 -> -u1`) flips the sign of the felt response (`(-u1) dot u2 = -(u1 dot u2)`), while joint reversal preserves it and hand-swap invariance holds (verified over all 676 exact rational unit-vector pairs).
- **Unconditional from the Two Rocks + `P1`–`P6` floor alone (`SUPPLIED (INTERNAL EXTRA)`):**
  - **What DERIVES on the floor alone:** Under `P1`–`P3`, `R(-theta) = R(theta)^T = R(theta)^(-1)`; the off-diagonal transfer generator `R(theta) - R(-theta) = 2 sin(theta) [[0, -1], [1, 0]]` is reversal-odd; the conserved signed hand charge `Q_hand = 2 Im(conj(a0) a1)` is invariant under `P2` and flips sign under hand swap `(a0, a1) -> (a1, a0)` (verified over 60 exact rational complex normalized states x 15 rational `P2` rotations). The product `sin(t1) sin(t2)` is swap-symmetric and reversal-odd in each transfer (`529/529` exact rational angle pairs), but factorizes into two independent 1D transfer amplitudes rather than a relative-angle lock.
  - **What EJECTS on the floor alone:** A relative-angle lock built from `P2` rotation angles `t1 - t2` fails reversal-oddness: `cos((-t1) - t2) = cos(t1 + t2) != -cos(t1 - t2)` fails on `441/529` exact rational pairs (`EJECTED`, `E1`), and `sin(t1 - t2)` is swap-antisymmetric and fails reversal-oddness on `462/529` pairs (`EJECTED`, `E2`). `P4` phases depend only on non-negative scalar separation `r >= 0` and have no sign reversal.
  - **Candidate 3D lock observables (exact classification):**
    - `u1 dot u2`: scalar, swap-symmetric, reversal-odd in each transfer, even under joint flip, `O(3)` and `O_h` invariant.
    - `(u1 dot u2)^3`, `(u1 dot u2)^5` (any odd power): satisfy the exact same symmetry and reversal-oddness tests; excluded only by supplying bilinearity (`X3`).
    - `(u1 dot n_hat)(u2 dot n_hat)`: bilinear, swap-symmetric, reversal-odd, `O(3)` invariant; the most general bilinear `SO(3)`-invariant scalar of `(u1, u2, n_hat)` is `a (u1 dot u2) + b (u1 dot n_hat)(u2 dot n_hat) + d n_hat dot (u1 x u2)`, where swap symmetry kills `d` uniquely (proved symbolically) leaving two free couplings `a, b` unless `n_hat`-independence is supplied (`X4`).
    - `|u1 dot u2|`: reversal-even (`EJECTED`, `E3`).
    - `u1 x u2` and `n_hat dot (u1 x u2)`: swap-antisymmetric and flip under improper `O_h` reflections (pseudovector / pseudoscalar; `EJECTED` as handedness-free scalar locks, `E4`).
    - `O_h` cubic form `sum_k u1_k u2_k (u1_k^2 + u2_k^2)`: swap-symmetric, reversal-odd, `O_h` invariant, but breaks `SO(3)` invariance (exact rational rotation sends `2 -> 22/27`).
  - **Required handouts (`SUPPLIED (INTERNAL EXTRA)`):** `X1` spatial direction assignment `u` in 3D per transfer; `X2` the oriented-lock coupling `u1 dot u2` itself; `X3` bilinearity in each transfer; `X4` separation-direction independence (`b = 0`) and overall scale `K1`.

## 2. Check (1): Stacking Oriented Locks (Roundness & Closed Shells)

**Verdict: DEAD END (NO roundness and NO closed shells without supplied degree-two coupling).**
- **Topology (`DERIVED`):** Shared-hand chains of length `L = 1..8` have `V = L + 1`, `E = L`, `V - E = 1`, zero cycles, zero closed shells. Full binary trees (`P6`, `N = 1..8`) have `V = 1 + 2N`, `E = 2N`, `V - E = 1`, zero closed shells.
- **Multiplicative lock chains (`EJECTED`, `E5`):** Weighting an `L`-step chain on 6 axis directions by `prod_{k=1}^{L-1} (u_k dot u_{k+1})` kills every right-angle turn (`u_k dot u_{k+1} = 0`). For `L = 2..5`, exactly `6 * 2^(L-1)` walks out of `6^L` survive and 100% stay strictly on a single 1D axis (zero corners, zero closed shells, maximum 4th-moment anisotropy `2/5`).
- **No supplied degree-two coupling (`EJECTED`, `E6`):** Under conservation-only step weights `2(w_x + w_y + w_z) = 1` with unequal axes (tested at `(1/4, 1/8, 1/8)`, `(1/3, 1/12, 1/12)`, `(1/5, 3/20, 3/20)` for `L = 1..8`), exact second moments are `<x^2> = 2 w_x L`, `<y^2> = 2 w_y L`, `<z^2> = 2 w_z L`. Without supplied equal-axis weighting `w_x = w_y = w_z = 1/6` (`X5`), the distribution is ellipsoidal at leading degree 2 and never round.
- **Even with supplied equal-axis `O_h` weighting (`DERIVED` anisotropy):** Exact 4th-moment excess `<x^4 + y^4 + z^4>/<r^4> - 3/5` for `L = 1..8` is strictly positive: `2/5, 3/20, 6/65, 1/15, 6/115, 3/70, 2/55, 3/95`. The 6-neighbor discrete Laplacian Green function has exact harmonic correction `(1/4) H4 / r^7` where `H4 = x^4 + y^4 + z^4 - 3(x^2 y^2 + y^2 z^2 + z^2 x^2)` (`d4(1/r)/(12 H4/r^9) = 7/2`, `nabla^2(H4/r^7)/(H4/r^9) = -14`), giving exact axis-to-diagonal relative anisotropy `(1/4 - (-1/6)) r^(-2) = (5/12) r^(-2)` matching `e2bf3cb`. The 48 Legendre empty site shells for `n <= 300` (first at `n = 7`) remain empty.

## 3. Check (2): Far-Field Falloff vs Return-Path Seal (`e2bf3cb`)

**Verdict: CONSISTENT WITH RETURN-PATH SEAL (`1/R^3` loop-to-loop; `1/R^2` only for single-loop vector potential or unclosed transfer force).**
Exact symbolic multipole expansions in `eps = 1/R` over all 9 orientation pairs of unit plaquettes (`xy, yz, zx`) across 7 exact rational unit directions (63 loop-loop pairs + 21 single-loop checks):
- **Raw oriented lock (no Green function):** `R^0` (no distance decay; `EJECTED` as far-field law, `E7`).
- **Two unclosed single transfers under `1/R` conservation Green function (`DERIVED` given `X6`):** potential `(u1 dot u2)/R`, force `(u1 dot u2)/R^2`. Violates steady-state closure (`sum u_i != 0`).
- **Single closed neutral loop vector potential `A(R)` under `1/R` Green function (`DERIVED` given `X6`):** `1/R` coefficient is identically `0`; `1/R^2` coefficient is identically `(m x n_hat)/R^2`; `1/R^3` coefficient is `0`. Gives `1/R^2` coupling only against an unclosed test transfer `J_test dot A(R)`.
- **Two closed neutral loops under `1/R` Green function (`DERIVED` given `X6`):** `1/R` coefficient is `0`, `1/R^2` coefficient is `0`, `1/R^3` coefficient is identically `3(m1 dot n_hat)(m2 dot n_hat) - m1 dot m2`, and `1/R^4` coefficient is `0` in all 63 pairs; loop-to-loop force falls as `1/R^4`. Fully consistent with `e2bf3cb` (`D26`) and `30cfd5b` (`D6`).

## 4. Check (3): Large-Body Contact Threshold vs `A_EGT`

**Verdict: DEAD END (NO floor-selected large-body contact threshold near `A_EGT`).**
- **Empirical input status:** `A_EGT` is treated as `EMPIRICAL INPUT` with pedigree, not a free parameter.
- **No switch-on from stacking (`DERIVED`):** Coherent oriented-lock stacking scales strictly as `N1 * N2` with `1/R` and `1/R^2` loop-to-loop coefficients identically `0` for all `N = 1..500`, matching `b5f9533` (`D1, D2`). Random-orientation stacking has mean `0`, single-pair variance `1/3`, and loop-loop second moment `(2/3) N1 N2 R^(-6)` across all 7 rational directions.
- **Saturation cap `N*` (`DERIVED` null):** `N* = n_coh * L^3` with `n_coh = min(4, k - 1)/4` (`k = 2..12`, `L = 1..20`) has 0 hits on `A_EGT` and 0 hits on `floor(A_EGT)` (denominator divides 4 and volume is a cube, whereas `floor(A_EGT)` is squarefree and `A_EGT` has denominator 5).
- **Contact count families (`EJECTED` as parameter-free derivation, `E8`):** Zero hits on `A_EGT` across all 7 tested families. Zero hits on `floor(A_EGT)` in ordered pairs `k(k-1)` (`k = 1..59`), non-orthogonal axis pairs `4m` (`m = 1..199`), total axis pairs `4m^2` (`m = 1..29`), cube surface `6L^2` (`L = 1..29`), icosahedral shells `10k^2 + 2` (`k = 1..19`), and `Z^3` lattice balls minus origin (`R^2 = 1..50`; nearest count `388` at `R^2 = 20`). Only octahedral shells `4k^2 + 2` (at unselected `k = 10`) and tree edges `2N - 2` (at unselected `N = 202`) hit `floor(A_EGT)`, confirming `464632c` and `b5f9533`.

## 5. Nulls and Closed Successor Branches (Zero Open Items)

- **N1 (Null: `P2` relative angle `cos(t1 - t2)` fails reversal-oddness).** Killed by `441/529` exact rational failures. Successors closed: (1) `sin(t1 - t2)` -> fails reversal-oddness `462/529` and swap-antisymmetric (`E2`); (2) `sin(t1) sin(t2)` -> reversal-odd and swap-symmetric (`DERIVED`), but factorized 1D amplitudes, not a relative-angle lock; (3) `|u1 dot u2|` -> reversal-even (`E3`); (4) supplied 3D `u1 dot u2` (`X1`–`X4`) -> conditional reversal-oddness `DERIVED`.
- **N2 (Null: stacking oriented locks yields neither roundness nor closed shells without degree-two coupling).** Killed by `V - E = 1`, 1D multiplicative collapse, and anisotropic second moments. Successors closed: (1) multiplicative chain `prod(u_k dot u_{k+1})` -> strictly 1D (`E5`); (2) conservation-only unequal weights -> ellipsoidal (`E6`); (3) supplied equal-axis `O_h` weights (`X5`) -> asymptotic degree-2 isotropy only, retaining positive 4th-order anisotropy (`2/5` down to `3/95` for `L = 1..8`), Green-function anisotropy `(5/12) r^(-2)`, and 48 Legendre empty shells.
- **N3 (Null: oriented lock generates no `1/R^2` loop-to-loop far-field decay).** Killed by `R^0` raw lock and exact zero `1/R, 1/R^2` coefficients in 63 loop-loop pairs. Successors closed: (1) raw lock -> `R^0` (`E7`); (2) unclosed transfers with `1/R` Green function -> `1/R^2` force, violates closure; (3) single closed loop vector potential `A(R)` -> `(m x n_hat)/R^2` against open test transfer; (4) two closed neutral loops -> `1/R^3` dipole potential, `1/R^4` force, matching `e2bf3cb`.
- **N4 (Null: oriented-lock stacking derives no large-body contact threshold near `A_EGT`).** Killed by linearity and zero hits across `N*` and `Z^3` balls. Successors closed: (1) saturation cap `N* = n_coh L^3` -> 0 hits; (2) pair/axis/cube/icosahedral families -> 0 hits; (3) octahedral `4k^2 + 2` and `2N - 2` -> hit integer floor only at unselected `k = 10` and `N = 202` (`E8`); (4) random-orientation stacking -> mean `0`, `R^(-6)` variance.

## 6. Ledger

- **DERIVED (15):** `P2` reversal-odd generator; conserved swap-odd hand charge `Q_hand`; `sin(t1) sin(t2)` 1D reversal-odd product; conditional reversal-oddness of `u1 dot u2` given `X1`–`X4`; swap symmetry killing triple product in bilinear `SO(3)` form; chain and `P6` tree `V - E = 1` (no closed shells); exact anisotropic second moments `2 w_k L`; exact 4th-order cubic anisotropy for `L = 1..8`; exact `(5/12) r^(-2)` Green-function anisotropy; 48 Legendre empty shells (`n <= 300`); single-loop vector potential `(m x n_hat)/R^2`; closed loop-to-loop `1/R = 0, 1/R^2 = 0, 1/R^3 = 3(m1 dot n_hat)(m2 dot n_hat) - m1 dot m2`; open-transfer `1/R^2` force vs loop-loop `1/R^4` force; strict `N1 * N2` coherent stacking with zero `1/R, 1/R^2` switch-on; random-orientation zero mean and `1/3` / `(2/3) R^(-6)` second moments.
- **SUPPLIED (BASE POSTULATE) (8):** Two Rocks mechanism (`M1` two hands, `M2` emptying merge) and six base postulates (`P1`–`P6`).
- **SUPPLIED (INTERNAL EXTRA) (6):** `X1` 3D spatial direction assignment per transfer; `X2` oriented-lock coupling `u1 dot u2`; `X3` bilinearity; `X4` separation-direction independence and scale `K1`; `X5` equal-axis `O_h` degree-two weighting; `X6` 3D `1/R` conservation Green function (chain resolvent from `e2bf3cb` / `30cfd5b`).
- **EMPIRICAL INPUT (1):** `A_EGT` (with pedigree; not a free parameter).
- **EJECTED (8):** `E1` `P2` `cos(t1 - t2)` as reversal-odd lock; `E2` `P2` `sin(t1 - t2)` as swap-symmetric reversal-odd lock; `E3` `|u1 dot u2|` lock; `E4` `u1 x u2` and `n_hat dot (u1 x u2)` as handedness-free scalar locks; `E5` multiplicative oriented-lock chain as shell/roundness generator; `E6` conservation-only unequal-axis weights as roundness generator; `E7` raw oriented lock as far-field decay law; `E8` parameter-free `A_EGT` contact threshold from oriented-lock stacking.
- **EXTERNAL-POSTULATE-UN-REBUILT (0)** (no external physics framework graded against).
- **OPEN HINGE (0)** (new open hinges; prior `H1`–`H6` unchanged).
- **ASSERTED: 0.** Open items: 0.

## 7. Pre-Seal Score

- **7/7 PREDICTED held:** `S1` (conditional reversal-oddness `DERIVED`), `S2` (floor derives 1D swap-oddness while 3D `u1 dot u2` remains `SUPPLIED (INTERNAL EXTRA)`), `S3` (uniqueness of `u1 dot u2` needs bilinearity and `s`-independence; `u1 x u2` swap-antisymmetric), `S4` (no closed shells or roundness without supplied degree-two coupling), `S5` (4th-order anisotropy and `5/12 r^(-2)` residual persist), `S6` (`R^0` raw, `1/R^2` single-loop `A(R)` / open-transfer force, `1/R^3` closed loop-to-loop), `S7` (no floor-selected threshold near `A_EGT`).

## 8. Hygiene

Counts and exact rationals only: zero floating-point numbers, zero banned symbols, zero external-clock or rate symbols. Automated `hygiene_scan.py` passed with **0 hits** on both `PRESEAL.md` and this file.

# Open-Loop Population Run (t142u, 2026-12-22)

- **Pre-seal:** `/workspace/egt_audit/open_loop_population_2026-12-22/PRESEAL.md`, written `2026-12-22 06:16:35 EST` before reading any repository file or running any script (`sha256: e4ff88bc429c4287133ca6b3ba574b2d13a6aab6a880ca5777c1bdf70820ea09`, unchanged).
- **Verification script:** `/workspace/egt_audit/open_loop_population_2026-12-22/open_loop_population_check.py` (Python arbitrary-precision `int`, `fractions.Fraction`, and `sympy`; zero floating-point arithmetic).
- **Exact checks:** **32,503 passed, 0 failures** (`run.log`).
- **Scope:** Cold exact-math test on the Two Rocks floor (`M1` two hands holding non-negative integer counts, `M2` emptying merge) plus base postulates `P1`-`P6` (`code/two_rocks_silicon.py`), with no external physics framework used as ground truth.

## Verdict

1. **Does counting force closure?** **YES on every finite address and quantity set (`DERIVED`).** An open-loop population that is always transferring and never completing a circuit cannot exist on a finite address set with conserved finite integer quantity:
   - Strict emptying merges (`M1`, `M2`) halt at step `N - 1` with `0` cycles (`E1`, `EJECTED` as an ongoing transfer mechanism).
   - Ongoing transfers on `M` finite addresses (via supplied fractional transfer `X2` or relocation `X3`) hit `100%` forced address revisit and closed directed cycle formation by walk length `L = M` (pigeonhole), and finite integer quantity `Q` bounds the state space to `W(M, Q) = C(Q + M - 1, M - 1)` states, forcing state-space cycles (`D2`, `D3`).
   - Vertex-balanced populations (`div(v) = 0`) decompose `100%` into closed directed cycles (`D4`); any nonzero open flux `S >= 1` depletes a finite source pool `Q` in at most `floor(Q / S) <= Q` unit steps unless a return path closes the circuit (`D5`).
   - Sustaining unending non-closing transfers requires an extra supplied handout: either an unbounded supply of fresh addresses (`X4`) or an external source-sink reservoir outside finite conservation (`X7`).
2. **Does `1/R^2` survive from scale `1` to `10^61`?** **ONLY conditionally (`DERIVED` given `X4` or `X7`, plus supplied 3D embedding `X5` and supplied `1/R` conservation Green function `X6`), and ONLY when the population carries a nonzero net open displacement vector `D_net`:**
   - **Coherent aligned open loops:** sustain `U ~ N (D_open dot d_t) / R` and radial force `F_R ~ N (D_open dot d_t) / R^2` on an open test transfer at every scale `N` from `1` to `10^61`, with **0 scale thresholds** (`D8`, `D12`).
   - **Paired (open loop + return leg) populations:** cancel `1/R` potential and `1/R^2` force identically to `0` at every `N` from `1` to `10^61`, dropping to `1/R^2` single-loop vector potential on an open test transfer and `1/R^3` loop-to-loop potential (`1/R^4` force), consistent with `e2bf3cb`, `b5f9533`, and `fe18358` (`D9`, `D12`).
   - **Isotropic 24-orientation open loops:** even when every individual loop remains open, `1/R`, `1/R^2`, and `1/R^3` ALL vanish identically (`D10`, `E4`).
   - **Uncorrelated random 6-axis open loops:** ensemble mean is `0`, exact second moment `E[|D_net|^2] = N`, cancellation probability `P(D_net = 0) = 0` for all odd `N` and `< 1` for even `N`, giving random-sign RMS force `~ sqrt(N) / R^2` whose variance-to-coherent-squared ratio `1 / (3 N)` falls strictly monotonically from `1/3` at `N = 1` to `1 / (3 * 10^61)` at `N = 10^61` with **0 scale thresholds** (`D11`, `D12`).

## Section 1: Precise Definition of an Open Loop on the Two Rocks Floor

On the Two Rocks floor (`M1` two hands holding non-negative integer counts, `M2` emptying merge `E(A, B) = (A + B, 0)`, base postulates `P1`-`P6`), a **transfer** moves quantity along a directed edge `u -> v`. A **population** of `E` unit transfers forms a directed multigraph with vertex divergence `div(v) = out(v) - in(v)` and net open flux `S = sum_{div(v) > 0} div(v) = sum_{div(v) < 0} (-div(v))`.

- **Open path / open loop:** a connected directed transfer path whose start and end addresses differ (`S >= 1`, nonzero net endpoint divergence `D_net = sum_a d_a != 0` when embedded in 3D space `X5`). In the 3D plaquette test model, a unit square has 4 directed edges; an **open loop** consists of 3 edges (missing the 4th return leg), giving `D_net = (0, 1, 0)`, while adding the 4th edge gives a **closed loop** with `D_net = (0, 0, 0)` and loop moment `m = (0, 0, 1)`.
- **Three ways to attempt ongoing transfers:**
  1. Strict emptying merges (`M2`, floor only): halts at `N - 1` steps.
  2. Fractional transfer (`X2`, `0 < q < q_A`, both hands stay occupied) or address relocation (`X3`) on a finite address set `M`: forces closure by pigeonhole and finite state space.
  3. Unbounded fresh addresses (`X4`, `M -> infinity`) or external source-sink reservoir (`X7`): avoids closure only by leaving finite count sets.

## Section 2: Positives (`DERIVED`)

- **`D1` (Strict emptying-merge halt and acyclicity, floor alone):** Starting from `N` occupied addresses, each strict emptying merge reduces the occupied count by `1` while conserving total quantity `Q`. Every maximal sequence halts at exactly `N - 1` moves with `1` occupied address holding `Q`, and satisfies the forest identity `V - E = m >= 1` with `0` cycles. Exhaustively verified across all `2 + 12 + 144 + 2,880 = 3,038` maximal sequences for `N = 2..5` (matching `N! * (N - 1)!`) and symbolically for all `N >= 1`.
- **`D2` (Pigeonhole forced closure on finite addresses, given `X2` or `X3`):** On `M` addresses without self-loops, total directed walks of length `L` equal `M * (M - 1)^L`, and simple (cycle-free, open) walks equal `M! / (M - L - 1)!` for `L <= M - 1` and **exactly `0` for all `L >= M`**. Exhaustively verified for `M = 2..5` (at `L = M`: `2/2`, `24/24`, `324/324`, and `5,120/5,120` walks are forced to revisit an address and contain a closed directed cycle).
- **`D3` (Finite state-space forced cycle, given `X2` or `X3`):** For conserved non-negative integer total quantity `Q` distributed over `M` addresses, the number of distinct states is exactly `W(M, Q) = C(Q + M - 1, M - 1)` (exhaustively verified for `M = 2..5`, `Q = 1..8`). Any ongoing transfer sequence of length `>= W(M, Q)` must revisit a prior state and close a cycle in state space.
- **`D4` (Zero-divergence Euler cycle decomposition):** In every directed edge population, `sum_v div(v) = 0` and `S_source = S_sink`. Whenever `div(v) = 0` at every vertex (`S = 0`) and `E >= 1`, `100%` of edges decompose completely into closed directed cycles with `0` open paths remaining. Exhaustively verified across all `3,438` directed edge populations for `M = 3, E = 1..4` (`6 + 36 + 216 + 1,296`) and `M = 4, E = 1..3` (`12 + 144 + 1,728`).
- **`D5` (Finite-quantity source depletion):** For any open population with net open flux `S >= 1` and finite initial integer source quantity `Q`, repeating the open transfers depletes the source pool in `floor(Q / S) <= Q` unit steps (verified for `Q = 1..40, S = 1..10` and `Q = 10^61`). Sustaining the transfer past depletion requires a return path that drives `div(v) -> 0` and closes the circuit into cycles.
- **`D6` (Single-object multipole hierarchy, given `X5` and `X6`):** Under the supplied 3D embedding (`X5`) and `1/R` conservation Green function (`X6`), exact Legendre expansion across `9` rational unit directions `n_hat` and `5` test directions `d_t` plus `3` orthogonal loop planes verifies all 4 exact leading terms:
  - Open loop on open test transfer: `U ~ (D_open dot d_t) / R`, radial force `F_R ~ (D_open dot d_t) / R^2`.
  - Closed loop on open test transfer: `1/R` coeff `= 0`, `U ~ ((m_s x n_hat) dot d_t) / R^2`, radial force `F_R ~ 2 ((m_s x n_hat) dot d_t) / R^3`.
  - Open loop on closed test loop: `1/R` coeff `= 0`, `U ~ -(D_open dot (m_t x n_hat)) / R^2`, radial force `F_R ~ 1/R^3`.
  - Closed loop on closed test loop: `1/R = 0`, `1/R^2 = 0`, `U ~ [3 (m_s dot n_hat)(m_t dot n_hat) - m_s dot m_t] / R^3`, radial force `F_R ~ 1/R^4` (matching `e2bf3cb`, `b5f9533`, `fe18358`).
- **`D7` (Shift invariance of the `1/R` open-loop monopole):** The `l = 0` (`1/R` potential / `1/R^2` force) coefficient `D_net dot d_t` depends only on the vector sum `D_net = sum_a d_a` and is independent of edge positions.
- **`D8` (Coherent open-loop superposition, given `X5`, `X6`):** For `N` aligned open loops, `U_lead = N (D_open dot d_t) / R` and `F_R = N (D_open dot d_t) / R^2` (verified directly for `N = 1..20` and by linearity for all `N >= 1`).
- **`D9` (Paired open-plus-return cancellation, given `X5`, `X6`):** Pairing each open loop with its return leg forces `D_net = 0`, canceling `1/R` potential and `1/R^2` force identically to `0` for all `N >= 1` and dropping the leading terms to `1/R^2` (open test) and `1/R^3` (loop-to-loop) (verified `N = 1..20` and symbolically for all `N`).
- **`D10` (Isotropic open-loop cancellation, given `X5`, `X6`):** Summing `24` open loops over the octahedral rotation group `O` yields `D_net = (0, 0, 0)` and sets the `1/R`, `1/R^2`, and `1/R^3` coefficients identically to `0` across all `9 x 5 = 45` direction-test pairs even though every individual loop stays open.
- **`D11` (Random 6-axis open-loop statistics, given `X5`, `X6`):** Exhaustive enumeration of all `6^N` configurations for `N = 1..5` (`6 + 36 + 216 + 1,296 + 7,776 = 9,330` configurations) verifies exact mean `E[D_net] = (0, 0, 0)`, exact second moment `E[|D_net|^2] = N`, `P(D_net = 0) = 0` for every odd `N`, and exact even-`N` return fractions `1/6` (`N = 2`) and `5/72` (`N = 4`). For any `N >= 1`, the ratio of random-orientation variance to coherent-squared amplitude is exactly `1 / (3 N)`.
- **`D12` (Uniform scaling from `1` to `10^61`, zero thresholds):** Across all `265` exact scale points `N = 2^k` (`k = 0..203`, with `2^202 < 10^61 < 2^203`) and `N = 10^m` (`m = 0..61`), every combinatorial closure bound (`N - 1` strict halt, pigeonhole revisit at `L = M`, `floor(Q / S) <= Q` depletion) and every far-field law (coherent `N / R^2`, paired `0`, random variance ratio `1 / (3 N)` strictly decreasing) holds identically with **0 scale thresholds or crossovers**.
- **`D13` (`P4` global-`r` decay vs `P5` scale invariance):** From `P4`, `d|C(r)|/dr = (1/3)(5 - 2r) exp(-r/3)`, peaking at `r = 5/2` and strictly negative for all `r > 5/2`. At binary depth `r = 203` (the `2^k` depth of `10^61`), exact integer bounds (`407 * 10^25 < 19^22`) prove `|C(203)| < 10^(-25)`. Thus a shared global `P4` scale breaks scale invariance across `1 .. 10^61` (inheriting `OPEN HINGE H4`), while `P5` per-scale reset keeps the multipole exponent unchanged.

## Section 3: Dead Ends (`EJECTED`, each with >= 3 closed successor branches)

- **`E1` (Strict emptying merges sustain ongoing non-closing transfers):**
  - *Failing step:* `M2` drops occupied address count `m -> m - 1` per move, forcing halt at step `N - 1` (`D1`).
  - *Closed successor branches:* (1) Empty-hand swap alternation `(Q, 0) -> (0, Q) -> (Q, 0)` (`X1`) closes immediately into a period-2 cycle (verified `Q = 1..50`); (2) Fractional transfer `X2` on finite `M` hits pigeonhole and finite state-space closure (`D2`, `D3`); (3) Address relocation `X3` on finite `M` hits the same pigeonhole bound `L = M` (`D2`); (4) Unbounded fresh addresses `X4` avoids closure only by abandoning finite count sets.
- **`E2` (Finite-address, finite-quantity open populations avoid closure indefinitely):**
  - *Failing step:* Walk length `L = M` forces `0` simple walks (`D2`); finite state space `W(M, Q) = C(Q + M - 1, M - 1)` forces state revisit (`D3`); source depletion hits at `<= Q` steps (`D5`).
  - *Closed successor branches:* (1) Adding return paths to avoid depletion drives `div(v) -> 0` and forces `100%` cycle decomposition (`D4`); (2) Restricting to acyclic graphs bounds total walk length strictly by `<= M - 1` (`D2`); (3) Allowing unbounded fresh addresses (`X4`) or external source-sink reservoirs (`X7`) leaves finite conservation.
- **`E3` (Unconditional `1/R^2` far-field from open loops on the Two Rocks floor alone):**
  - *Failing step:* The Two Rocks floor (`M1`, `M2`, `P1`-`P6`) supplies neither 3D spatial coordinates nor a `1/R` distance kernel; raw transfers carry `R^0` (as sealed in `fe18358`).
  - *Closed successor branches:* (1) Supplying 3D embedding `X5` and `1/R` Green function `X6` yields `1/R^2` force for coherent open loops on an open test transfer (`D6`, `D8`); (2) Testing an open loop against a closed test loop drops the force to `1/R^3` (`D6`); (3) Closing both source and test loops drops the potential to `1/R^3` and force to `1/R^4` (`D6`, `D9`).
- **`E4` (Every population of individually open loops sustains `1/R^2`):**
  - *Failing step:* Superposition depends on the vector sum `D_net = sum_a d_a`; orientation-balanced open loops cancel `D_net` to `0` identically (`D10`).
  - *Closed successor branches:* (1) Coherent alignment preserves `N / R^2` force (`D8`); (2) Isotropic `O`-symmetric 24-loop shell cancels `1/R`, `1/R^2`, and `1/R^3` identically to `0` (`D10`); (3) Random 6-axis orientations give zero ensemble mean and `1/sqrt(N)`-suppressed random-sign RMS amplitude `sqrt(N) / R^2` (`D11`).
- **`E5` (A population-size threshold between `1` and `10^61` switches the falloff exponent):**
  - *Failing step:* Linearity of superposition and exact monotonicity of `1 / (3 N)` and `(N - 2) / (N - 1)` admit no switch across `265` checked scales from `1` to `10^61` (`D12`).
  - *Closed successor branches:* (1) Coherent open scaling stays `N / R^2` at all `N <= 10^61` (`D12`); (2) Paired closed scaling stays `0` at `1/R^2` and `1/R^3` loop-to-loop at all `N <= 10^61` (`D12`); (3) Shared global `P4` scale suppresses amplitude exponentially (`< 10^(-25)` at depth `203`) rather than switching to a `1/R^2` power law (`D13`).

## Section 4: Claim Ledger

- **DERIVED (13):** `D1`-`D13`.
- **SUPPLIED (BASE POSTULATE) (8):** Two Rocks mechanism (`M1` two hands holding non-negative integer counts, `M2` emptying merge) and six base postulates (`P1`-`P6`).
- **SUPPLIED (INTERNAL EXTRA) (7):** `X1` empty-hand swap alternation; `X2` fractional transfer (`0 < q < q_A`); `X3` address relocation; `X4` unbounded fresh address supply (`M -> infinity`); `X5` 3D spatial embedding; `X6` 3D `1/R` conservation Green function (`K1`); `X7` external source-sink reservoir outside finite quantity conservation.
- **EJECTED (5):** `E1`-`E5`.
- **OPEN HINGE (0 new):** inherits existing `H4` (`P4` global scale breaking vs `P5` scale invariance).
- **ASSERTED: 0.**
- **Open items: 0.**

## Section 5: Pre-Seal Score

- **7/7 PREDICTED held:** `S1` (strict emptying merges halt at `N - 1`, `0` cycles), `S2` (finite-address pigeonhole closure at `L = M` and finite state space `W(M, Q)`), `S3` (finite-quantity depletion at `<= Q` steps and Euler cycle decomposition at `div = 0`), `S4` (single open loop `1/R` potential / `1/R^2` force vs closed loop `1/R^2` test potential / `1/R^3` loop-to-loop), `S5` (coherent `N / R^2`, paired `0`, isotropic `0`, random zero mean with `sqrt(N) / R^2` RMS), `S6` (zero scale thresholds from `1` to `10^61`), `S7` (required handouts `X4`/`X7` for non-closing transfers and `X5`/`X6` for `1/R^2`).

## Section 6: Hygiene

Counts and exact rationals only: zero floating-point numbers, zero banned symbols, zero external-clock or rate symbols. Automated `hygiene_scan.py` passed with **0 hits** on both `PRESEAL.md` and this file.

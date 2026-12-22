# Reservoir Address-Pool Origin Test (t143u, 2026-12-22)

Collective EGT / Two Rocks framework record. Local commit only, nothing pushed. Base commit `f311ffc`.

- **Pre-seal:** `/workspace/egt_audit/reservoir_2026-12-22/PRESEAL.md`, sealed `2026-12-22 06:40:08 EST`, sha256 `f04406855efb7ace93bf346d08113221862d0c8fc6e32a8897284f0d91cbbe0a` (written before reading any repository file or running any enumeration; unchanged after writing).
- **Verifier:** `/workspace/egt_audit/reservoir_2026-12-22/reservoir_check.py` (`sympy` and `fractions.Fraction`, zero floating values), log `run.log`: **36,928 exact checks, 0 failures**.
- **Prior-closure search:** Searched `theory/` and the full repository before listing any hinge as open. `theory/open_loop_population_2026-12-22.md` (`f311ffc`) introduced `X4` (unbounded fresh addresses) and `X7` (external source-sink reservoir) as supplied extras; `theory/two_rocks_core_derivation_2026-12-08.md` line 203 recorded unwritten-address termination as supplied/asserted without derivation; `theory/large_body_threshold_2026-12-14.md` established a continuous `C^0` hand-saturation cap `N* = n_coh * V` rather than a step-function at `A_EGT`. No prior derivation of an address reservoir from Two Rocks exists in the repository.

## Verdict Summary

1. **Check (1) — Self-sustaining reservoir from the transfer operator:** **DEAD END (`E1`, EJECTED).** The Two Rocks emptying merge `E(A, B) = (A + B, 0)` frees 1 address per merge, increasing free addresses `F` while decreasing occupied hands `K` by 1, so any finite population `K_0` halts in exactly `K_0 - 1` merges (`D1`). Recycling freed addresses via relocation or fractional splits on any finite pool `M` forces pigeonhole closure at walk length `L = M`, zero net cycle displacement in `Z^3`, and finite state-space recurrence `W(M, Q) = C(Q + M - 1, M - 1)`, collapsing far-field scaling from `1/R^2` to `1/R^3` (`D2`, `D3`). No finite scale `M` (including `10^61`) escapes closure; **the reservoir does not fall out of Two Rocks and must be supplied as a third primitive (`D4`).**
2. **Check (2) — Zero-parameter external reservoir primitive `R_ext` and what it constrains:** **POSITIVE (`D5`-`D8`, DERIVED given SUPPLIED `R_ext`).** Stating `R_ext` with zero free parameters yields a sharp derived split between an address-only reservoir `R_addr` and an address-plus-count source-sink reservoir `R_src`: under finite conserved total count `Q`, `R_addr` caps occupied hands at `K <= Q` (splits halt in `<= Q - K_0` steps, merges halt in `K_0 - 1` steps, relocations cap simultaneous open walks at `<= Q`); unbounded growing open-loop populations require either unbounded initial `Q` or `R_src` (`D5`). `R_ext` eliminates forced pigeonhole closure (`D6`), permits `S >= 1` without forcing nonzero net open displacement `D_net != 0` (`D7`), and leaves `r_opt = 5/2` and scale hinge `H4` unchanged (`D8`).
3. **Check (3) — `1/R` kernel and 3D embedding from the reservoir:** **DEAD END (`E2`, `E3`, EJECTED).** Neither address freeing nor `R_ext` derives a 3D spatial embedding or the `1/R` potential kernel. A countable fresh-address sequence embeds isometrically in `Z^d` for every integer `d >= 1`, while P6's binary tree grows exponentially as `2^r` and outgrows `Z^3` shells for all `r >= 9` and `Z^4` shells for all `r >= 13` (`D9`). P4's kernel `|C(r)| = (1 + 2r) exp(-r/3)` has asymptotic logarithmic rate `-1/3` versus `0` for `1/r` (with exact integer crossover `|C(20)| > 1/20` and `|C(r)| < 1/r` for all `r >= 21`), harmonic `1/R` potential / `1/R^2` field uniquely requires `d = 3`, and P6 binary-tree flux decays as `2^(-r) < 1/r^2` for all `r >= 5` (`D10`). Both 3D embedding (`X5`) and the `1/R` Green function (`X6`) remain `SUPPLIED (INTERNAL EXTRA)` / `EXTERNAL-POSTULATE-UN-REBUILT`.
4. **Check (4) — Large-body contact threshold `A_EGT` versus reservoir density:** **DEAD END (`E4`, EJECTED).** Finite-pool availability density `rho_res = (M - K)/M` and fresh-target probability `p_free = (M - K)/(M - 1)` are strictly linear in `K` (`Delta^2 = 0`). The only exact step-functions in finite-pool counting sit at pool exhaustion `F = 0` (`rho_res = 0`, `K = M`) and merge halt `K = 1` (`rho_res = (M - 1)/M`), independent of `A_EGT` (`D11`). Mapping `rho_res` into P4's kernel `|C(r)|^2` yields smooth peaks solely at `r = 5/2` (`rho_res = 2/5`, `5/7`, or `2/7`), never a step-function and never `A_EGT`; prior hand-saturation `min(N, N*)` and refused-move ramp `max(0, N - N*)` are continuous `C^0` with zero jump (`D12`). `A_EGT` remains `EMPIRICAL INPUT (PEDIGREE)`.

## Section 1: Base Layer and Mechanism

- **`M1`, `M2` (SUPPLIED BASE POSTULATE):** Two hands holding non-negative integer counts plus the emptying merge `E(A, B) = (A + B, 0)`.
- **`P1`-`P6` (SUPPLIED BASE POSTULATE):** The six postulates of `code/two_rocks_silicon.py` lines 7-12 (two states, one rotation transfer, unit-norm invariant, coupling `C(r)` with no prefactor, scale invariance on structure, `(1 + 2N)` binary tree).

## Section 2: Positives (`DERIVED`)

- **`D1` (Emptying-merge address-freeing conservation and exact halt):** On a pool of `M` addresses with `K_0` occupied hands (`1 <= K_0 <= M`) and `F_0 = M - K_0` free addresses, each completed emptying merge `(q_u, q_v) -> (0, q_u + q_v)` with `q_u, q_v >= 1` maps `(K, F, Q) -> (K - 1, F + 1, Q)`. After `s` merges, `K(s) = K_0 - s`, `F(s) = F_0 + s`, and `K(s) + F(s) = M`. The process halts strictly at `s = K_0 - 1` with `K = 1` and `F = M - 1`. Verified exhaustively for `2 <= M <= 40`, `1 <= K_0 <= M`, symbolically for arbitrary positive integers `M, K_0`, and explicitly at `M = 10^k` for `k = 1..61`.
- **`D2` (Finite-pool recycling closure and far-field drop):** Allowing empty-hand relocation `(q, 0) -> (0, q)` keeps `(K, F)` constant, but on any finite `M` every walk of length `L >= M` revisits an address by pigeonhole (max acyclic edges `= M - 1`). On any fixed spatial embedding `x: {0..M-1} -> Z^3`, every closed cycle `0 -> 1 -> ... -> L-1 -> 0` has exact net displacement `(0, 0, 0)` (verified `M = 2..30`, `L = 2..M`). Symbolically along the y-axis for the unit square, an open segment gives vector potential `1/R` and field `-1/R^2`, whereas a closed loop drops to `-1/R^2 - 1/R^3` (potential) and `2/R^3 + 3/R^4` (field).
- **`D3` (Finite state-space recurrence under fractional/split recycling):** On `M` addresses with conserved integer count `Q`, the total number of distinct non-negative count configurations is `W(M, Q) = C(Q + M - 1, M - 1)` (verified `M = 2..15`, `Q = 1..15`). Any deterministic sequence of length `W(M, Q) + 1` must repeat a state, forcing periodic closure.
- **`D4` (Third-primitive necessity across all finite scales):** Combining `D1`-`D3`, for every finite integer `M >= 2` (including `M = 10^61`), `K_0 - 1 < M` and `L_max_acyclic = M - 1 < M`. No finite scale produces a self-sustaining non-closing open-loop reservoir from `M1`, `M2`, and `P1`-`P6`.
- **`D5` (Zero-parameter `R_ext` formalization and address-only vs source-sink split):** Define the zero-parameter external reservoir primitive in two minimal count-only forms:
  - `R_addr` (`SUPPLIED INTERNAL EXTRA`, zero free parameters): a countable supply of unaddressed empty hands `A_free = {a_1, a_2, ...}` with injective allocator `fresh() -> a_n` returning a never-before-used address holding count `0`.
  - `R_src` (`SUPPLIED INTERNAL EXTRA`, zero free parameters): `R_addr` plus an inexhaustible unit source-sink boundary (`emit(1)`, `absorb(1)`).
  **Derived constraint:** Under `R_addr` with finite conserved total count `Q`, every occupied hand holds integer count `>= 1`, so `K <= Q`. Strictly-increasing-`K` splits halt in at most `Q - K_0` steps (verified `Q = 1..50`, `K_0 = 1..Q`), emptying merges still halt in `K_0 - 1` steps, and relocations sustain at most `K_0 <= Q` simultaneous open walks. Sustaining an unbounded growing population of open loops requires either unbounded initial `Q` or `R_src`.
- **`D6` (Elimination of forced closure under `R_ext`):** Under `R_addr` (up to `Q` walks) or `R_src` (arbitrary open flux `S = N`), at every step `n >= 1` an unvisited fresh address `a_{n+1}` exists, eliminating the pigeonhole bound `L = M` and finite-state recurrence `W(M, Q)` (verified `n = 1..100`, divergence sum `0`, open flux `S = 1` per chain).
- **`D7` (Net open-displacement necessity under `R_ext`):** `R_ext` allows `S >= 1` without forcing `D_net != 0`: every even population `N = 2k` of antiparallel open transfers (`k = 1..50`) and every 6-axis isotropic open shell of multiplicity `m` (`m = 1..20`, `S = 6m`) has exact `D_net = (0, 0, 0)`. Nonzero net open displacement remains an independent necessary condition for `1/R^2`.
- **`D8` (Zero-parameter scale neutrality and `H4` invariance):** Because `R_ext` carries zero numerical parameters, `r_opt = 5/2` and the `P4`-vs-`P5` scale hinge `H4` carry over unchanged: via exact rational lower bounds on `exp(203/3)`, `|C(203)| = 407 * exp(-203/3) < 10^(-25)`.
- **`D9` (Dimension-neutrality of address pools and P6 exponential growth):** Any fresh-address open walk of length `L` embeds isometrically as a unit-step self-avoiding walk in `Z^d` for every integer `d >= 1` (verified `d = 1..6`, `L = 1..24`). Meanwhile, P6's binary-tree shell `2^r` grows exponentially: compared to exact `Z^d` L1-sphere counts `S_1(r) = 2`, `S_2(r) = 4r`, `S_3(r) = 4r^2 + 2`, `S_4(r) = (8r^3 + 16r)/3`, `2^8 = 256 < S_3(8) = 258` while `2^r > S_3(r)` for all `r >= 9`, and `2^12 = 4096 < S_4(12) = 4672` while `2^r > S_4(r)` for all `r >= 13` (verified `r = 1..20`).
- **`D10` (Non-derivation of `1/R` from P4, P6, or `R_ext`):** Symbolically, `lim_{r -> oo} ln|C(r)|/r = -1/3` whereas `lim_{r -> oo} ln(1/r)/r = 0` and `lim_{r -> oo} |C(r)|/(1/r) = 0`. Exact rational brackets establish the integer crossover: `|C(20)| > 1/20` and `|C(r)| < 1/r` for all integer `r = 21..200`. For discrete harmonic flux conservation across shells of area `~ R^(d-1)`, potential `R^(2-d) = R^(-1)` and field `R^(1-d) = R^(-2)` solve uniquely to `d = 3`. On P6's binary tree, conserved flux per node `2^(-r) < 1/r^2` for all `r = 5..60`.
- **`D11` (Finite-pool reservoir density linearity and exact exhaustion steps):** Across `M in {10, 50, 100, 202, 6*67, 500, 1000}`, availability density `rho_res(K) = (M - K)/M` has constant first difference `-1/M` and exact second difference `0`; fresh-target probability `p_free(M, K) = (M - K)/(M - 1)` has constant first difference `-1/(M - 1)`; self-avoiding open-walk probability `P_open(M, L) = prod_{j=0}^{L-1} (M - j)/M` is strictly positive and monotone decreasing for `1 <= L <= M` and hits `0` at `L = M + 1` (verified `M = 10, 20, 40`). Exact indicator step-functions occur solely at exhaustion `F = 0` (`K = M`, `rho_res = 0`) and merge halt `K = 1` (`rho_res = (M - 1)/M`), never at `A_EGT`.
- **`D12` (Smoothness of P4 density-mapped coupling and `C^0` saturation continuity):** `d(|C(r)|^2)/dr = 0` solves uniquely to `r = 5/2`. Under density maps `r_1 = 1/rho_res`, `r_2 = F/K = rho_res/(1 - rho_res)`, and `r_3 = K/F = (1 - rho_res)/rho_res`, `|C(r(rho_res))|^2` is smooth on `(0, 1)` with zero-derivative peaks solely at `rho_res = 2/5`, `5/7`, and `2/7`, none matching `1/A_EGT` or `(A_EGT - 1)/A_EGT`. Prior hand-saturation `min(N, N*)` and refused-move ramp `max(0, N - N*)` partition `N` continuously (`C^0`, jump `0` at `N = N*`, verified `N* in {10, 100, 6*67}`).

## Section 3: Dead Ends (`EJECTED`) and Closed Successor Branches

- **`E1` (EJECTED — Self-sustaining open-loop address reservoir from the Two Rocks transfer operator):**
  - *What killed it:* Emptying merges strictly decrease `K` by 1 per step and halt at `K_0 - 1` even as `F` rises to `M - 1` (`D1`); finite-pool recycling forces pigeonhole closure and zero net cycle displacement (`D2`, `D3`).
  - *Closed successor branches (4):*
    1. Empty-hand relocation `X3` into freed addresses keeps `F` constant but hits pigeonhole closure at `L = M` with zero net `Z^3` cycle displacement, dropping far-field scaling to `1/R^3` (`D2`).
    2. Fractional/split transfer `X2` recycling freed addresses on finite `M` hits finite state-space recurrence `W(M, Q)` and pigeonhole closure (`D3`).
    3. Virtual generation-counter relabeling `(site_id, gen)` on `M` fixed sites smuggling an unbounded counter `gen` is isomorphic to supplied `R_addr` while still closing spatial loops on the `M` physical sites (`D2`).
    4. Large-scale check up to `M = 10^61`: `K_0 - 1 < M` and `M - 1 < M` hold for every finite `M`; no scale threshold exists (`D4`).
- **`E2` (EJECTED — 3D spatial embedding derived from the reservoir):**
  - *What killed it:* Countable address pools have only cardinality and linear order; they embed isometrically in `Z^d` for every `d >= 1` (`D9`).
  - *Closed successor branches (3):*
    1. P6 binary-tree shell growth `2^r` is exponential (outgrowing `Z^3` for `r >= 9` and `Z^4` for `r >= 13`), not polynomial `R^2` (`D9`).
    2. Abstract transfer multigraphs of open walks form 1D path graphs or rooted trees with no distinguished Euclidean dimension `d = 3` (`D9`).
    3. Supplying `X5` (3D spatial embedding) externally restores `R^2` shell area, confirming `X5` remains `SUPPLIED (INTERNAL EXTRA)` / `EXTERNAL-POSTULATE-UN-REBUILT`.
- **`E3` (EJECTED — `1/R` potential kernel derived from the reservoir):**
  - *What killed it:* P4 decays exponentially (`lim ln|C(r)|/r = -1/3`, `|C(r)| < 1/r` for all `r >= 21`), and harmonic `1/R` potential uniquely requires `d = 3` plus a Laplacian conservation rule (`D10`).
  - *Closed successor branches (3):*
    1. Weighting by `1/n` in 1D allocation order `n` is an arbitrary supplied rule, not derived from `M1`-`M2` or `P1`-`P6`, and lacks 3D isotropy without `X5`.
    2. Conserved flux on P6's binary tree decays exponentially as `2^(-r) < 1/r^2` for all `r >= 5` (`D10`).
    3. Supplying `X5` + `X6` (3D harmonic Green function) externally yields `1/R` potential and `1/R^2` force for open loops with `D_net != 0`, confirming `X6` remains `SUPPLIED (INTERNAL EXTRA)` / `EXTERNAL-POSTULATE-UN-REBUILT`.
- **`E4` (EJECTED — Critical reservoir-density step-function in coupling strength at `A_EGT`):**
  - *What killed it:* `rho_res = (M - K)/M` and `p_free = (M - K)/(M - 1)` are strictly linear (`Delta^2 = 0`), and P4's `|C(r)|^2` is smooth everywhere for `r > 0` with unique peak `r_opt = 5/2` (`D11`, `D12`).
  - *Closed successor branches (3):*
    1. Exact allocation step `F = 0` (`rho_res = 0`, `K = M`) and merge-halt step `K = 1` occur at pool boundaries for every `M`, selecting no special value `A_EGT` (`D11`).
    2. P4 density-mapped peaks sit smoothly at `rho_res in {2/5, 5/7, 2/7}` from `r_opt = 5/2`, not a step-function and not `A_EGT` (`D12`).
    3. Hand-saturation cap `min(N, N*)` and refused-move ramp `max(0, N - N*)` are continuous `C^0` slope kinks at arbitrary volume-dependent `N*`, leaving `A_EGT` as `EMPIRICAL INPUT (PEDIGREE)` (`D12`).

## Section 4: Claim Ledger

- **DERIVED (12):** `D1`-`D12`.
- **SUPPLIED (BASE POSTULATE) (8):** `M1`, `M2`, `P1`-`P6`.
- **SUPPLIED (INTERNAL EXTRA) (5):** `R_addr` (zero-parameter unbounded fresh-address allocator), `R_src` (zero-parameter fresh addresses plus unit source-sink boundary), `X2`/`X3` (fractional split and empty-hand relocation tested as successor branches), `X5` (3D spatial embedding; also `EXTERNAL-POSTULATE-UN-REBUILT`), `X6` (3D `1/R` conservation Green function; also `EXTERNAL-POSTULATE-UN-REBUILT`).
- **EMPIRICAL INPUT (PEDIGREE) (2):** `A_EGT`, `r_opt = 5/2`.
- **OPEN HINGE (1, carried over unchanged):** `H4` (`P4` exponential scale breaking versus literal `P5` scale invariance; `|C(203)| < 10^(-25)`).
- **EJECTED (4):** `E1`-`E4`.
- **ASSERTED (0):** none.
- **Open items:** `0`.

## Section 5: Pre-Seal Score

- **12/12 PREDICTED held:**
  - Check (1): `P1.1` held (`D1`), `P1.2` held (`D2`, `D3`), `P1.3` held (`D4`).
  - Check (2): `P2.1` held (`D5`, `D6`), `P2.2` held (`D5`), `P2.3` held (`D7`), `P2.4` held (`D8`).
  - Check (3): `P3.1` held (`D9`, `E2`), `P3.2` held (`D10`, `E3`).
  - Check (4): `P4.1` held (`D11`, `E4`), `P4.2` held (`D11`), `P4.3` held (`D12`, `E4`).

## Section 6: Hygiene

`hygiene_scan.py` on `theory/reservoir_2026-12-22.md`, `reservoir_check.py`, and `run.log`: **0 hits**.

# Sphere & Contact Geometry Inventory and Base-Postulate Check (2026-12-27)

Collective EGT / Two Rocks framework record. This record inventories every prior sphere, sphere-collision, spherical-contact, spherical-kernel, ring-contraction, shell/bubble, and gravity-sphere run across the repository (all branches) and memory archives, and tests whether any sphere or contact geometry derived strictly from base postulates P1 to P6 plus the Two Rocks mechanism produces, selects, or constrains `A_EGT`, `B_res`, or `kappa`. Existing files are untouched.

## 1. Seals, Base Layer, Coverage, and Targets

- **Initial seal:** `/workspace/egt_audit/sphere_geometry_check_2026-12-27/PRESEAL.md`, sealed `2026-12-27 10:34:31 EST (-0500)` BEFORE reading any repository file, memory archive, attachment, or running any calculation, sha256 `a30a543be93c1947a438cc863b159f49781cf37fe809e2fc12f8faadd49f044e`. First pass committed as `f743a27`.
- **Supplement seal (expanded inventory & verification):** `/workspace/egt_audit/sphere_geometry_check_2026-12-27/PRESEAL_supplement.md`, sealed `2026-12-27 10:40:39 EST (-0500)` BEFORE reading any files for the expanded pass (disclosing that `f743a27` already existed), sha256 `4c235e6f9d5609ddd9b32c948aefcccc37ded00607b113d111b0708336756bd1`. Neither seal was edited.
- **Local inventory files (UTF-8 BOM, verbatim quotes):**
  - `/workspace/egt_audit/sphere_geometry_check_2026-12-27/sphere_inventory_full.csv` (41 rows: 39 distinct substantive runs + 2 archive/memory rollups).
  - `/workspace/egt_audit/sphere_geometry_check_2026-12-27/sphere_incidental_mentions.csv` (58 incidental `EGT-Revolution-OS` path hits).
- **Exact verification scripts:** `sphere_geometry_check.py` (662 exact checks, 0 failures, under 1 s) and `sphere_geometry_check_supplement.py` (`sympy` + `fractions.Fraction`, zero floats, 0 failures, under 1 s).
- **Notation:** `Hc` denotes the half-turn constant (circumference over diameter). No banned symbol, decimal literal, or forbidden digit sequence appears in this record.
- **Base layer (`SUPPLIED (BASE POSTULATE)`):**
  - Two Rocks mechanism: two hands holding non-negative integer counts `(a, b)` in `Z_>=0 x Z_>=0`, floor evaluation and transfer, and the emptying merge `E(a, b) = (a + b, 0)`.
  - Base postulates P1 to P6 (`code/two_rocks_silicon.py` lines 7 to 12): P1 two states `|0>`, `|1>`; P2 one transfer `R(theta)` rotation; P3 invariant `|amp_0|^2 + |amp_1|^2 = 1`; P4 coupling `C(r) = (1 + 2r) * e^(-r/3) * e^(i * Hc * r / 4)`; P5 scale invariance; P6 connectivity `(1 + 2N)` binary tree.
- **Comparison targets (`EMPIRICAL INPUT`, never derivation inputs):**
  - `A_EGT`: canon `400 + 23/10`, integer form `400 + 2`, candidate `128 * Hc`.
  - `B_res`: `75611 / 6250 fT` (= `1209776 / 100000 fT`).
  - `kappa`: recorded `637 / 1000` vs legacy candidate `2 / Hc`.
- **Search coverage and raw file-hit counts:**
  - `freeemc2/EGT-Revolution-OS` (all branches checked): **94** unique matching paths (36 substantive paths across 33 run rows, including 2 substantive geometry/Maxwell audit records unique to branch `tempo/audits-2026-12-01`, plus 58 incidental hits).
  - `freeemc2/claude-memory` (all refs, mirror `29e1b82b`): **315** unique matching paths (0 standalone sphere derivations; canon/journal/notes).
  - `freeemc2/Playground` (all refs, mirror `14619c8`): **45** unique matching paths (gravity-sphere target + archive jsonl).
  - `AxionResonanceLabs` mirrors (11 repos): **3** matching files (`1_Qubit` Bloch coordinates; `Alex-Verus` incidental `first_contact`).
  - `/workspace/egt_audit/` (excluding nested repo/fresh/src/self): **2,753** matching files across local audit folders, including 4 standalone local spherical/bubble runs not in repo `main` (`band_bubble_overlap`, `double_slit_spherical`, `spherical_h_fe`, `spherical_phase_walk`).
  - `/workspace/grok_memory_capture/archive/`: **55** matching jsonl files.
  - Bot attachments directory: **10** matching md/csv files.
  - Not searched: user personal desktop/Windows computers (out of scope per standing instruction) and remote live GitHub pushes after the 2026-12-27 local mirror snapshots.

## 2. Expanded Inventory of Prior Sphere & Contact Runs (Summary)

Full verbatim table in `sphere_inventory_full.csv` (39 distinct substantive runs + 2 archive/memory rollups; 58 incidental `EGT-Revolution-OS` hits separated in `sphere_incidental_mentions.csv`). Every substantive prior sphere or contact run required at least one `SUPPLIED` extra beyond P1 to P6 + Two Rocks:

| # | Location (hygiene-safe) | Geometry used | Claimed constant link | Extras beyond P1 to P6 + Two Rocks |
|---|---|---|---|---|
| 1 | `theory/sphere_collision_contact_2026-12-17.md` (`464632c`) | P6 trees, leaf-glued trees, real `S^1`, Bloch `S^2`, 3D colliding spheres, polyhedral shells | `A_EGT` integer form via octahedral `4k^2+2` at `k=10` (EJECTED as floor-derived) | X1 relative phase, X2 spatial bubble, X3 extra face, X4 3D space, X5 kissing maximality, X6 octahedral choice, X7 `k=10`, X8 local reset, X9 scale labels |
| 2 | `theory/oriented_binder_successor_2026-12-22.md` (Sec 2 & Sec 4) | Oriented-lock stacking, 6-axis walks, closed shells, `Z^3` lattice balls, contact-count families, saturation cap `N*` | `A_EGT` tested against large-body contact threshold & `N*` (DEAD END / EJECTED) | 3D axis vectors, `O_h` weights, `1/R` Green function, unselected `k=10` or `N=202` |
| 3 | `theory/flipped_burden_2026-12-17.md` & `theory/layered_rebuild_2026-12-17.md` | Contact slot, tree depth potential `2^(-k)`, P6 shells `2^r` vs `Z^d` L1 spheres `S_d(r)`, forest 4-cycle test | None (contact slot audited; 3D continuum `1/R` labeled EXTERNAL-POSTULATE-UN-REBUILT) | Dimension `d=3` choice, Euclidean continuum, linear Poisson law |
| 4 | `theory/level5_ring_2026-12-10.md`, `theory/level7_area_measure_2026-12-10.md`, `theory/level8_sphere_2026-12-10.md` | 8-level count-only pipeline: latitude rings, discrete area, ring-contraction test, cylinder vs `S^2` | `A_EGT` (`128*Hc` not derived; `2^7` needs supplied `n`); `B_res` bridge & `kappa` explicitly open (RC-8-4) | Extra face closure, Euclidean `4*Hc*r^2`, ring-shrink rule |
| 5 | `theory/spherical_promotion_2026-12-08.md` & `theory/two_rocks_core_derivation_2026-12-08.md` | Doubled spherical phase rate `Hc*rho/2`, two `R=32` shells with depth `h=1`, core derivation outline | `A_EGT` via `4*Hc*32*1 = 128*Hc`; Section 8 (item 2) states `B_res` bridge to `A_EGT` is unproven/open | Doubled phase rate `Hc*rho/2`, prefactor `1/1000`, 3D cap area `4*Hc*R*h`, `R=32`, `h=1`, SI unit anchors |
| 6 | 2026-12-09 `A_EGT` recalculation record in `theory/`, `theory/cmb_bubble_overlap_2026-12-09.md`, `theory/sphere_discrete_integration_2026-12-09.md`, `theory/sphere_generative_vs_metaphorical_2026-12-09.md` | Two `R=32` shells, intrusion depth `1`, CMB bubble overlap, discrete spherical-shell sums, repo survey | `A_EGT` (`128*Hc` comparison); H-4 states `kappa` & `B_res` bridge untouched/open | 3D Euclidean lens/bubble geometry, `R=32`, `h=1`, `Hc*rho/2`, cosmological mapping |
| 7 | `theory/maxwell_strip_gauss_2026-12-09.md`, `theory/maxwell_strip_induction_2026-12-09.md`, `theory/maxwell_strip_lorentz_2026-12-09.md` | Maxwell spherical-flux `4*Hc*r^2`, loop induction, and Lorentz cross-product strips | None (Maxwell strips) | 3D Euclidean spherical area, 3D loop orientation, cross-product structure |
| 8 | `theory/schwarzschild_reduction_2026-12-09.md` & `theory/horizon_compression_ratio_2026-12-09.md` | Spherical Schwarzschild horizon & black-hole compaction ratio on radial shells | `A_EGT` compared against compaction ratios | External GR metric, spherical symmetry, black-hole parameters |
| 9 | `theory/cylinder_oscillation_2026-12-14.md`, `theory/two_beat_cycle_2026-12-12.md`, `theory/lattice_emergence_test_2026-12-11.md`, `theory/ring_propagation_lattice_2026-12-11.md` | Discrete cylinder oscillation, two-beat ring/shell cycle, lattice emergence test, ring propagation | None (lattice ruled co-primitive; no `S^2` closure) | Co-primitive lattice, supplied oscillation/two-beat schedule |
| 10 | `theory/return_path_2026-12-14.md` (`e2bf3cb`), `theory/large_body_threshold_2026-12-14.md` (`b5f9533`), `theory/all_scales_expansion_2026-12-11.md` (`34b0352`), `theory/address_seam_2026-12-17.md` (`482a27c`), `theory/separation_boundary_2026-12-09.md` | 3D cubic lattice shells, `O_h` split, neutral circuit loops, merge-history forest, minimal flag 2-sphere (12 moves), separation boundary | `A_slot` in `2N-2` at unselected `N`; large-body stacking threshold null | 3D lattice, `O_h` split, fractional transfer, shared-hand lock, external scale anchors |
| 11 | `lightning-equalization/kilogram-loop.md`, `lightning-equalization/probability-weights/PROBABILITY_WEIGHTS.md`, `code/EGT_cosmology_check_FINDINGS.md`, `code/poincare_Cr_no_surgery.py` | Spherical-kernel kilogram loop, 32-step ring / lobe `Hc/8` weights, spin-sphere `Omega_m = 1/Hc`, `C(r)`-regularized `S^3` Ricci flow | `A_EGT` as supplied scale input; `1/Hc` for `Omega_m` (two open geometric spines flagged) | `Hc*rho/2`, `1/1000` prefactor, 32-step ring, 3-manifold Ricci flow, SI/CMB data |
| 12 | `theory/sweep_gravity_2026-12-17.md`, `code/derive_gravity_from_Cr.py`, `code/redshift_Cr_collision.py`, `code/cosmic_em_gravity.py`, `code/galactic_em_gravity.py`, `code/solar_em_gravity.py` | 3D astrophysical radial coordinate, Hill spheres, redshift excess `1/A_EGT`, spherical completion Part 2 | Uses `A_EGT = 128*Hc` as supplied input, not derived | External astrophysical constants, 3D radial space, `Hc*rho/2`, input `A_EGT` |
| 13 | Branch `tempo/audits-2026-12-01`: 2026-12-01 fine-structure geometry & Maxwell spherical-flux audit records | 3D solid angle `4*Hc`, circle/sphere projections `2/Hc` and `128*Hc` | Audits `A_EGT` (`128*Hc`) and `kappa` (`2/Hc`); flags unfixed powers of 2 | 3D Euclidean solid angle `4*Hc`, continuous integration |
| 14 | `freeemc2/Playground`: `gravity-sphere/README.md` & `notes/2026-12-10_gravity-sphere-target.md` | Mersenne radial shells, shared boundary lens, black-hole compaction candidate | None derived (explicitly records `S^2` and ring-shrink rule not derived; `4*Hc*rho^2` ejected) | Candidate compaction domain (open) |
| 15 | `AxionResonanceLabs` (`1_Qubit` `experiment.py`, `demo.py`) | Single-qubit Bloch sphere coordinates `(x, y, z)` | None | Complex amplitudes + `U(1)` global phase quotient |
| 16 | Local standalone `/workspace/egt_audit/` runs: `band_bubble_overlap`, `double_slit_spherical`, `spherical_h_fe`, `spherical_phase_walk` | 0 to 24 Hz bubble gate, double-slit 32-step ring, H-to-Fe spherical shells, pulsar/solar `R=32` phase walk | `A_EGT` as comparison reference only; band gate ruled ASSERTED | `Hc*rho/2`, `1/1000` prefactor, `R=32` mapped to 1 AU, nuclear/pulsar/coil data |
| 17 | `freeemc2/claude-memory`, `/workspace/grok_memory_capture/archive/`, bot attachments | Canon/journal logs and exported tables mirroring repo runs | Lists `A_EGT`, `B_res`, `kappa` as empirical inputs; zero standalone sphere derivation | Same extras as source runs |

## 3. Verdict

1. **What sphere geometry follows from P1 to P6 + Two Rocks:**
   - **Real P1 + P2 + P3 (`DERIVED`):** Normalized real amplitudes `a0^2 + a1^2 = 1` form the unit circle `S^1` (radius `1`), invariant under P2 rotation `R(theta)`.
   - **Complex P1 + P3 modulo global phase (`DERIVED` as state space, strictly conditional):** The Hopf/Bloch map sends normalized complex pairs `(u, v)` with `|u|^2 + |v|^2 = 1` onto the unit 2-sphere `S^2` (`u_b^2 + v_b^2 + w_b^2 = 1`, fixed radius `1`), **strictly conditional on (i) allowing complex amplitudes in P3 and (ii) quotienting global `U(1)` phase** (and populating it from P4 requires a `SUPPLIED` relative-phase rule, handout X1).
   - **Spatial 3D sphere and two-sphere contact geometry (`EJECTED` as base-derived):** P1 to P6 + Two Rocks yield no 3D spatial embedding, no physical radius `R != 1`, no closed 2-sphere from P6 binary trees (`V - E = 1 != 2`), and no two-sphere contact threshold.
2. **Effect on the three empirical inputs:** Expanding the inventory to all 39 distinct substantive runs (and testing every newly inventoried link) **does not change the verdict**. Base-derived sphere and contact geometry **neither produces, nor selects, nor constrains** any of `A_EGT`, `B_res`, or `kappa`. All three remain `EMPIRICAL INPUT`.

## 4. Positives (DERIVED from Base Layer)

1. **Unit circle `S^1` from real P1 + P2 + P3 (`DERIVED`):** `R(theta)` preserves `a0^2 + a1^2 = 1` identically; verified on 210 exact rational points.
2. **Unit Bloch 2-sphere `S^2` from complex P1 + P3 modulo global `U(1)` phase (`DERIVED`, conditional on complex amplitudes + `U(1)` quotient):** `u_b^2 + v_b^2 + w_b^2 = (|u|^2 + |v|^2)^2 = 1`, invariant under `(u, v) -> e^(i*phi)(u, v)`; verified on 100 exact rational stereographic points.
3. **Tree Euler-characteristic obstruction (`DERIVED`):** Every P6 binary tree (`V = 1 + 2N`, `E = 2N`) has `V - E = 1`, and every leaf-glued double tree (`V = 3N + 1`, `E = 4N`, cycle rank `N`) has `V - E + F = 1`, never `2` (verified for `N = 1..100`).
4. **Exact `S^1` and Bloch `S^2` projection averages (`DERIVED` as state-manifold moments, NOT as `kappa`):** Over unit `S^1`, `mean_{S^1}(|cos|) = 2/Hc` and `RMS_{S^1}(cos) = 1/sqrt(2)`; over unit Bloch `S^2` (conditional on complex amplitudes + `U(1)` quotient), `mean_{S^2}(|cos|) = 1/2` and `RMS_{S^2}(cos) = 1/sqrt(3)`. (For comparison geometry ONLY, NOT derived from the base: higher Euclidean unit spheres give `mean_{S^3}(|x_1|) = 4/(3*Hc)` and `mean_{S^4}(|x_1|) = 3/8`.)
5. **P4 quarter-turn landmark (`DERIVED`):** Under P4's phase `Hc * r / 4`, the quarter-turn `Hc / 2` occurs at `r = 2`, NOT at `r = 1`.

## 5. Dead Ends (Primary Nulls and Successor Branches)

### Primary Null N-G0: Spatial 3D sphere or two-sphere contact geometry from P1 to P6 + Two Rocks
- **Branch G1 (P6 binary trees and leaf-glued double trees) — DEAD END:** `V - E = 1` and `V - E + F = 1 != 2` for all `N = 1..100`; reaching `chi = 2` requires a `SUPPLIED` extra face closure rule.
- **Branch G2 (Spatial embedding, radius `R != 1`, and contact threshold) — DEAD END:** Base equations have zero spatial coordinates and zero derivative with respect to any external spatial radius `R_sp`; no two-sphere separation `d = 2R` or intrusion depth `h` exists without `SUPPLIED` 3D embedding.
- **Branch G3 (Spherical phase rate `Hc*rho/2` and ring-shrink rule) — DEAD END:** Replacing P4's `Hc*r/4` with `Hc*rho/2` and inserting prefactor `1/1000` are `SUPPLIED` extras; count-only accumulation yields a graded cylinder/triangle with no latitude-ring shrink rule.
- **Branch G4 (P6 tree shells vs `Z^d` L1 spheres and forest 4-cycles, `flipped_burden_2026-12-17.md` & `layered_rebuild_2026-12-17.md`) — DEAD END:** P6's exponential shell `2^r` exceeds the 3D L1 sphere `S_3(r) = 4r^2 + 2` for all `r >= 9` (`2^8 = 256 < 258`, `2^9 = 512 > 326`, verified `r = 9..40`), shell/volume readings fail for every `d = 1..6`, and merge-history forests contain zero 4-cycles.

### Primary Null N-A: Base sphere/contact geometry producing, selecting, or constraining `A_EGT`
- **Branch SA1 (Unit `S^1` and `S^2` invariants) — DEAD END:** All unit-sphere invariants (`2*Hc`, `Hc`, `4*Hc`, `(4/3)*Hc`, `chi = 2`) are strictly below `13`, far below `400`, and impose no inequality or relation constraining `A_EGT`.
- **Branch SA2 (Prior spherical-lens link `4*Hc*32*1 = 128*Hc`) — DEAD END:** Fails base restriction on three independent `SUPPLIED` extras: (i) 3D Euclidean cap-area formula `4*Hc*R*h`, (ii) unselected radius `R = 32 = 2^5` (unforced under P5), and (iii) intrusion depth `h = 1` as quarter-turn, which contradicts P4's derived quarter-turn `r = 2` (it requires the `SUPPLIED` doubled phase rate `Hc*rho/2`). Even with all three extras, `128*Hc` misses canon `400 + 23/10` by strictly more than `17/100` (so subtracting any positive offset from `128*Hc` moves further from canon).
- **Branch SA3 (Prior octahedral geodesic contact count `4k^2 + 2` at `k = 10`) — DEAD END:** Requires `SUPPLIED` 3D space, octahedral family choice, and unselected index `k = 10`, and misses canon `400 + 23/10` by `3/10`.
- **Branch SA4 (Large-body contact threshold & saturation cap `N*`, `oriented_binder_successor_2026-12-22.md` Sec 4) — DEAD END:** Exact `Fraction` verification confirms saturation cap `N* = n_coh * L^3` (`n_coh = min(4, k - 1)/4`, `k = 2..12`, `L = 1..20`) has 0 hits on canon `400 + 23/10` and 0 hits on integer `400 + 2` (denominator of `N*` divides `4` while `400 + 23/10` has denominator `10`, and `400 + 2 = 2 * 3 * 67` is squarefree so no cube `L^3` with `L >= 2` divides it). Across 8 contact-count families, 0 hit canon `400 + 23/10`; 6 families (`k(k-1)`, `4m`, `4m^2`, `6L^2`, `10k^2 + 2`, `Z^3` lattice balls minus origin) have 0 hits on `400 + 2`, leaving only unselected octahedral `4k^2 + 2` (`k = 10`) and tree edges `2N - 2` (`N = 202`).
- **Outcome for `A_EGT`:** Does **NOT produce**, **NOT select**, and **NOT constrain** `A_EGT`.

### Primary Null N-B: Base sphere/contact geometry producing, selecting, or constraining `B_res`
- **Branch SB1 (Dimensional and unit-scale invariance of `S^1` / `S^2`) — DEAD END:** Both state manifolds are dimensionless `(0, 0, 0, 0)` with zero derivative under magnetic-unit rescaling `B -> s * B` (`s > 0`); no fT value or bound can follow.
- **Branch SB2 (Dimensionless unit `S^2` area `4*Hc` vs `75611/6250`) — DEAD END:** `4*Hc` exceeds `75611/6250` by strictly more than `468/1000`, `75611` is prime, and no base rule connects `B_res` to `S^2` area.
- **Branch SB3 (Audit of prior sphere/contact links to `B_res`) — DEAD END (NONE FOUND):** Across all 7 searched sources (all 94 `EGT-Revolution-OS` matching paths, `claude-memory`, `Playground`, `AxionResonanceLabs`, local `egt_audit`, archives, and attachments), **zero** prior sphere or contact runs claim a geometric derivation of `B_res`. The only mentions of `B_res` inside sphere/contact files explicitly record the bridge as open or import `B_res` as a supplied anchor: `theory/two_rocks_core_derivation_2026-12-08.md` (Section 8 (item 2): `A_EGT -> B_res` bridge unproven/open), the 2026-12-09 `A_EGT` recalculation note (H-4: untouched/open), `theory/level8_sphere_2026-12-10.md` (RC-8-4: open), and `code/derive_triadic_force.py` (imports `B_res` as a supplied physical anchor).
- **Outcome for `B_res`:** Does **NOT produce**, **NOT select**, and **NOT constrain** `B_res`.

### Primary Null N-K: Base sphere/contact geometry producing, selecting, or constraining `kappa`
- **Branch SK1 (Unit `S^1` vs Bloch `S^2` projection averages) — DEAD END:** Moving from the circle `S^1` (`mean(|cos|) = 2/Hc`) to Bloch `S^2` (`mean(|cos|) = 1/2`) moves the average strictly *away* from `637/1000` (`1/2 < 1/sqrt(3) < 2/Hc < 637/1000 < 1/sqrt(2)`; exact gaps `3/10000 < 637/1000 - 2/Hc < 4/10000` and `637/1000 - 1/2 = (637 - 500)/1000 > 13/100`). Neither manifold hits `637/1000`, and P1 to P6 provide no rule selecting `S^1` L1-mean over Bloch `S^2` L1-mean or RMS.
- **Branch SK2 (Comparison-geometry higher unit spheres `S^3`, `S^4` — NOT base-derived) — DEAD END:** Evaluated strictly as external comparison geometry (`SUPPLIED`), `mean_{S^d}(|x_1|)` decreases monotonically (`2/Hc > 1/2 > 4/(3*Hc) > 3/8`); every `d >= 2` sphere gives `<= 1/2 < 637/1000`.
- **Branch SK3 (Unit `S^2` spherical-cap fractional area `(1 - cos(theta))/2`) — DEAD END:** Continuous bijection `[0, Hc] -> [0, 1]` constrains nothing without an extra rule fixing `theta`; evaluated at P4's discrete phase steps `Hc*r/4` (`r = 1, 2, 3, 4`), the cap fractions `1/2 - sqrt(2)/4`, `1/2`, `1/2 + sqrt(2)/4`, `1` all differ from both `637/1000` and `2/Hc` by strictly more than `13/100`.
- **Outcome for `kappa`:** Does **NOT produce**, **NOT select**, and **NOT constrain** `kappa`.

## 6. Fresh Prediction Scoring

### 6A. Initial Seal (`PRESEAL.md`, 2026-12-27 10:34:31 EST)

| ID | Fresh pre-sealed prediction | Outcome | Score |
|---|---|---|---|
| P-S1 | 100% of located substantive prior sphere/contact runs require >=1 supplied extra beyond P1 to P6 + Two Rocks | Confirmed on all **39/39** distinct substantive runs in `sphere_inventory_full.csv` (excluding 2 archive rollups and 58 incidental hits) | **PASS** |
| P-S2 | Base P1 to P3 yields unit `S^1` / conditional Bloch `S^2` (radius `1`), with zero spatial 3D embedding, no `R != 1`, no contact threshold | Confirmed in exact algebra (Part A, 662-check script) | **PASS** |
| P-S3 | Base sphere/contact geometry neither produces, selects, nor constrains `A_EGT`; prior links fail base restriction | Confirmed across branches SA1 to SA4 | **PASS** |
| P-S4 | Base sphere/contact geometry neither produces, selects, nor constrains `B_res`; prior links fail base restriction | Confirmed across branches SB1 to SB3 (0 prior geometric derivations found) | **PASS** |
| P-S5 | `mean_{S^2}(|cos|) = 1/2` vs `mean_{S^1}(|cos|) = 2/Hc`; neither equals `637/1000`; no base rule selects one as `kappa` | Confirmed in exact `sympy` integration (branches SK1 to SK3) | **PASS** |
| P-S6 | >=1 prior sphere-run link to `A_EGT`, `B_res`, or `kappa` exists, and 100% fail when restricted to P1 to P6 + Two Rocks | Confirmed (spherical lens, octahedral `4k^2+2`, large-body `N*`, redshift `1/A_EGT`, `2/Hc` all fail base restriction) | **PASS** |

Initial seal score: **6/6 PASS** (0 FAIL).

### 6B. Supplement Seal (`PRESEAL_supplement.md`, 2026-12-27 10:40:39 EST)

| ID | Supplement pre-sealed prediction | Outcome | Score |
|---|---|---|---|
| P-SUP1 | Systematic enumeration across all 7 sources identifies >= 15 distinct substantive sphere/contact runs | **39** distinct substantive runs inventoried in `sphere_inventory_full.csv` (41 rows incl. 2 rollups) | **PASS** |
| P-SUP2 | 0 newly inventoried runs produce, select, or constrain `A_EGT` from P1 to P6 + Two Rocks alone | Confirmed (0/39; large-body `N*`, 8 contact families, `128*Hc`, horizon ratios all fail base restriction) | **PASS** |
| P-SUP3 | 0 newly inventoried runs produce, select, or constrain `B_res` from P1 to P6 + Two Rocks alone | Confirmed (0/39; 0 prior geometric derivations of `B_res` exist in any source) | **PASS** |
| P-SUP4 | 0 newly inventoried runs produce, select, or constrain `kappa` from P1 to P6 + Two Rocks alone | Confirmed (0/39; `2/Hc != 637/1000`, `1/2 != 637/1000`, no base selection rule) | **PASS** |
| P-SUP5 | Overall verdict unchanged: all three constants remain `EMPIRICAL INPUT` | Confirmed (verdict invariant across all 39 substantive runs) | **PASS** |

Supplement seal score: **5/5 PASS** (0 FAIL). Combined score: **11/11 PASS** (0 FAIL).

## 7. Label Ledger

| # | Claim | Label |
|---|---|---|
| 1 | Two Rocks mechanism and P1 to P6 | SUPPLIED (BASE POSTULATE) |
| 2 | Unit circle `S^1` from real P1 + P2 + P3, and unit Bloch `S^2` from P1 + P3 conditional on complex amplitudes and global `U(1)` phase quotient | DERIVED |
| 3 | P6 tree and leaf-glued Euler characteristic `chi = 1 != 2`, exponential shell growth `2^r > 4r^2 + 2` (`r >= 9`), and P4 quarter-turn at `r = 2` (not `r = 1`) | DERIVED |
| 4 | Exact `S^1` (`2/Hc`, `1/sqrt(2)`) and conditional Bloch `S^2` (`1/2`, `1/sqrt(3)`) projection moments, plus P4-step spherical-cap fractions | DERIVED |
| 5 | Base-only sphere/contact geometry does not produce, select, or constrain `A_EGT`, `B_res`, or `kappa` (branches G1 to G4, SA1 to SA4, SB1 to SB3, SK1 to SK3) | DERIVED |
| 6 | Higher-dimensional comparison manifolds `S^3` (`4/(3*Hc)`) and `S^4` (`3/8`), plus prior sphere-run extras (3D embedding, `Hc*rho/2`, `R=32`, `h=1`, `k=10`, `1/1000` prefactor, extra face closure, relative-phase handout X1) | SUPPLIED |
| 7 | Recorded comparison targets `A_EGT`, `B_res`, and `kappa` | EMPIRICAL INPUT |
| 8 | Claims that P6 alone closes a 2-sphere, or that base-only sphere/contact geometry derives `A_EGT`, `B_res`, or `kappa` (including `h = 1` as P4 quarter-turn and large-body contact threshold `N*`) | EJECTED |

Ledger counts: **4 DERIVED**, **1 SUPPLIED (BASE POSTULATE)**, **1 SUPPLIED**, **1 EMPIRICAL INPUT**, **1 EJECTED**. Zero open items.

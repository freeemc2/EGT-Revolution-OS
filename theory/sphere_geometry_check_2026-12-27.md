# Sphere & Contact Geometry Inventory and Base-Postulate Check (2026-12-27)

Collective EGT / Two Rocks framework record. This record inventories prior sphere, sphere-collision, spherical-contact, spherical-kernel, ring-contraction, shell/bubble, and gravity-sphere runs across the repository (all branches), external mirrors, and local audit archives, and tests whether any sphere or contact geometry derived strictly from base postulates P1 to P6 plus the Two Rocks mechanism produces, selects, or constrains `A_EGT`, `B_res`, or `kappa`. Existing files are untouched.

## Post-Review Correction Note (Changes from Commit `ea05c8a`)

This post-review revision completes coverage and fixes remaining inventory, math-range, and scoring issues without adding a new pre-seal or new scored predictions (existing seals are untouched; overall verdict unchanged):
1. **Fixed missed constant mentions (`cmb_bubble_overlap` & `return_path`):** Updated `theory/cmb_bubble_overlap_2026-12-09.md` (L41, L46: two radius-32 shells, contact patch lens `4*Hc*32*1 = 128*Hc`; L116 C6: 1024-pairing ring tied to the lens, neither derived) and `theory/return_path_2026-12-14.md` (L94, L111: explicitly records the `A_EGT` slot as not shifted and `SUPPLIED` under S8). Re-scanned every remaining `None` row in `sphere_inventory_verified.csv` for `A_EGT`, `B_res`, and `kappa` mentions (0 additional links missed).
2. **Fixed SA4 `Z^3` lattice-ball universality check:** Checked every integer `R^2 = 1..50` (matching `oriented_binder_successor_2026-12-22.md`) rather than only integer radii `r`. Nearest counts straddle `400 + 2` at consecutive integer squared radii: `388` at `R^2 = 20` and `436` at `R^2 = 21`; because `B(R^2) - 1` is nondecreasing in `R^2` and every `x^2 + y^2 + z^2` is an integer, this straddle proves 0 hits for all real `R > 0`.
3. **Honest P-S1 scoring & non-blind seal disclosure:** Re-scored `P-S1` as **PARTIAL** (not PASS) because pure count-only ejection runs and target/survey notes in the inventory do not themselves invoke supplied sphere extras, even though 100% of *constructive* sphere runs do and 0 derive a sphere from the base alone. Explicitly disclosed that `PRESEAL_supplement.md` and `PRESEAL_correction.md` were written after earlier passes had read sources and are therefore **not blind**.
4. **Recorded phase-rate conflict & doubled-rate check:** Recorded the conflict between `claude-memory:journal.md` L3366, L3384 (2026-12-07: `Hc*rho/2` current, flat `Hc*r/4` retired; noted in `theory/layered_rebuild_2026-12-17.md` L26) and P4 in `code/two_rocks_silicon.py` L10 (`Hc*r/4`). Kept P4 as written, added an exact check (`sphere_geometry_postreview_check.py`, 129 checks, 0 failures) showing the verdict is unchanged under the doubled rate `Hc*r/2`, and reworded the EJECTED `h = 1` item to be explicitly relative to P4 as written.
5. **Completed local, `claude-memory`, and archive coverage:** Added 21 local-only `/workspace/egt_audit/` runs (including the 6 `rederive_2026-12-10` strips, `horizon_compression` draft, `cosmic_suite_spherical`, `spherical_phase_walk/pass2`, `sweep_negatives` Pass A & B, `si_strip_check`, `teensy_phase_audit`, `cylinder_sphere_audit_2026-12-17/PRESEAL.md`, `gaps_2026-12-10`, 4 additional `hinges/` strips, and `maxwell_bare_strip`), marked repo copies/staging appends (`sphere_integration/t95u/fetched.md|final.md`, `no_time_strip/append/*`, `rederive_2026-12-10/schwarzschild/source_2026-12-09_snapshot.md`) as copies, added 2 substantive `claude-memory` journal entries (`journal.md` L3384, `journal/2026-08.md` L646), and searched `Playground` `grok-memory/archive/` (107 jsonl), `/workspace/grok_memory_capture/archive/` (139 jsonl), and all 10 bot attachments (confirming 0 distinct unrepresented sphere runs). Updated `sphere_inventory_verified.csv` to 77 rows and re-verified 129/129 verbatim line quotes.

## 1. Seals, Base Layer, Phase-Rate Conflict, Coverage, and Targets

- **Initial seal (blind):** `/workspace/egt_audit/sphere_geometry_check_2026-12-27/PRESEAL.md`, sealed `2026-12-27 10:34:31 EST (-0500)` before reading any source file for this task, sha256 `a30a543be93c1947a438cc863b159f49781cf37fe809e2fc12f8faadd49f044e` (first pass committed as `f743a27`).
- **Supplement seal (not blind):** `/workspace/egt_audit/sphere_geometry_check_2026-12-27/PRESEAL_supplement.md`, sealed `2026-12-27 10:40:39 EST (-0500)` after `f743a27` had already read initial sources, sha256 `4c235e6f9d5609ddd9b32c948aefcccc37ded00607b113d111b0708336756bd1` (committed as `68979d6`).
- **Correction seal (not blind):** `/workspace/egt_audit/sphere_geometry_check_2026-12-27/PRESEAL_correction.md`, sealed `2026-12-27 11:03:15 EST (-0500)` after `68979d6` had already read repo and audit sources, sha256 `16f0e73a661f731d4ad877039731316ffe9c91f331b9d46b76a4b60f51ec97e0` (committed as `ea05c8a`). No seal was edited; this post-review revision adds no new pre-seal or scored predictions.
- **Verified local inventory files (UTF-8 BOM, line-verified verbatim quotes):**
  - `/workspace/egt_audit/sphere_geometry_check_2026-12-27/sphere_inventory_verified.csv`: **77 rows** (**76** distinct prior substantive entries + 1 self-reference row): 42 `EGT-Revolution-OS` (41 prior + 1 self-reference), 28 local-only `/workspace/egt_audit/`, 2 `AxionResonanceLabs`, 2 `Playground`, 3 `claude-memory`.
  - `/workspace/egt_audit/sphere_geometry_check_2026-12-27/sphere_incidental_verified.csv`: **52** incidental `EGT-Revolution-OS` paths with cited lines and reasons.
  - Quote verifier: `verify_inventory_quotes.py` (**129/129** verbatim line-number quote checks, 0 failures; exact 42 + 52 = 94 partition of `fast_scan/egt_os_unique_paths.txt`).
- **Exact verification scripts:** `sphere_geometry_check.py` (662 checks, 0 failures), `sphere_geometry_check_supplement.py` (0 failures), `sphere_geometry_correction_check.py` (320 checks, 0 failures), and `sphere_geometry_postreview_check.py` (129 checks, 0 failures, zero floats, under 1 s).
- **Notation:** `Hc` denotes the half-turn constant (circumference over diameter). No banned symbol, decimal literal, or forbidden digit sequence appears in this record.
- **Base layer (`SUPPLIED (BASE POSTULATE)`):**
  - Two Rocks mechanism: two hands holding non-negative integer counts `(a, b)` in `Z_>=0 x Z_>=0`, floor evaluation and transfer, and the emptying merge `E(a, b) = (a + b, 0)`.
  - Base postulates P1 to P6 (`code/two_rocks_silicon.py` lines 7 to 12): P1 two states `|0>`, `|1>`; P2 one transfer `R(theta)` rotation; P3 invariant `|amp_0|^2 + |amp_1|^2 = 1`; P4 coupling `C(r) = (1 + 2r) * e^(-r/3) * e^(i * Hc * r / 4)`; P5 scale invariance; P6 connectivity `(1 + 2N)` binary tree.
- **Record conflict on phase rate:** `claude-memory:journal.md` lines 3366 and 3384 (2026-12-07) record that the spherical phase law `Hc*rho/2` (quarter-turn at `rho = 1`, half-turn at `rho = 2`, full turn at `rho = 4`) is current and flat `Hc*r/4` is retired, while P4 in `code/two_rocks_silicon.py` line 10 retains `Hc*r/4` (already flagged in `theory/layered_rebuild_2026-12-17.md` line 26). This record keeps P4 as written and adds an exact doubled-rate check in Section 5 showing the verdict is unchanged under `Hc*r/2`.
- **Comparison targets (`EMPIRICAL INPUT`, never derivation inputs):**
  - `A_EGT`: canon `400 + 23/10`, integer form `400 + 2`, candidate `128 * Hc`.
  - `B_res`: `75611 / 6250 fT`.
  - `kappa`: recorded `637 / 1000` vs legacy candidate `2 / Hc`.
- **Coverage and remaining limits:**
  - **Fully read and line-verified:** all **94** unique matching paths in `freeemc2/EGT-Revolution-OS` (all branches; 42 substantive + 52 incidental), all **3** matching files in `AxionResonanceLabs` (11 repo mirrors), `Playground` `gravity-sphere/README.md` and `notes/2026-12-10_gravity-sphere-target.md`, `claude-memory` physics files + `journal.md` (L3363-3385) + `journal/2026-08.md` (L646), and all **28** standalone local-only sphere/contact/hinge runs in `/workspace/egt_audit/` (local staging/copy folders `sphere_integration/t95u/fetched.md|final.md`, `no_time_strip/append/*`, and `rederive_2026-12-10/schwarzschild/source_2026-12-09_snapshot.md` were verified as copies/appends of repo `main` files).
  - **Focused keyword search (0 new unrepresented runs found):** all **107** `jsonl` files in `Playground` `grok-memory/archive/` (12 focused hits), all **139** `jsonl` files in `/workspace/grok_memory_capture/archive/` (38 focused hits), and all **10** bot attachment copies — every hit duplicates runs already listed in `sphere_inventory_verified.csv`.
  - **Remaining limit:** non-physics business/journal files in `freeemc2/claude-memory` outside `physics/` and the cited journal entries were only keyword-scanned, and external computers were not touched.

## 2. Verified Inventory of Prior Sphere & Contact Runs (Grouped Summary)

Full row-by-row verbatim quotes (77 rows: **76** distinct prior substantive entries + 1 self-reference) live in `sphere_inventory_verified.csv`.

### 2A. `EGT-Revolution-OS` Substantive Runs (41 prior paths)

| # | Path (cited lines) | Verified Geometry / Mechanism | Constant Link (`A_EGT` / `B_res` / `kappa`) | Base Survival |
|---|---|---|---|---|
| 1 | `lightning-equalization/probability-weights/PROBABILITY_WEIGHTS.md` (L10, L26-28) | 16 by 16 path-integral ring contraction with `Hc/2` surviving lobe | `A_EGT = 256 * (Hc/2) = 128 * Hc` | Fails (`SUPPLIED` 16-step ring, 256, `Hc/2` lobe) |
| 2 | `lightning-equalization/kilogram-loop.md` (L7, L63-65, L80) | Spherical phase rebuild `Hc*rho/2` replacing flat `Hc*rho/4` | `A_EGT = 8` (flat), `4` (`2*Hc/(Hc/2)`), or `16` (doubled) | Fails (all `< 17 << 400`; `SUPPLIED` phase reading) |
| 3 | `lightning-equalization/redshift-excess/REDSHIFT_EXCESS.md` (L10, L36-44) | Ring contraction scaling at Earth `rho = 26/25` | Imports `A_EGT = 256 * (Hc/2)` for `(1/100)/A_EGT` | Fails (imports `A_EGT`; `SUPPLIED` Earth `rho`) |
| 4 | `code/EGT_cosmology_check_FINDINGS.md` (L50-73) | Part 2 spherical phase completion `Hc*rho/2`; full-turn averages | `kappa = 2/Hc` (`<|cos|>`) unchanged under `Hc*rho/2` | Fails (no base selection; `2/Hc != 637/1000`) |
| 5 | `code/cosmic_em_gravity.py` (L985, L1185-1199) | 32-step ring `1024*(Hc/8)`, `4*Hc*32`, sphere area `4*Hc*rho^2` at `rho = sqrt(32)` | `A_EGT = 128*Hc` vs canon `400 + 23/10` | Fails (`SUPPLIED` 32-step ring, `4*Hc*rho^2`, `sqrt(32)`) |
| 6 | `code/derive_gravity_from_Cr.py` (L196, L648-657) | Concentric `r'` rings + spherical completion `Hc*rho/2` | Explicitly notes `A_EGT` line not re-derived (L656-657) | Fails (`SUPPLIED` continuum rings, SI) |
| 7 | `code/derive_rstar_standoff.py` (L4, L19-21) | Radial standoff shell at `rho = 5/2` (`|C|^2` peak) | None | Fails (`SUPPLIED` 3D shell & coil SI) |
| 8 | `code/derive_triadic_force.py` (L7, L18-20, L36-37) | Restoring force onto `rho = (5/2)*r_star` shell | Imports `A_EGT`, `kappa`, `B_res` as supplied inputs | Fails (imports all three; derives none) |
| 9-10 | `code/galactic_em_gravity.py` (L9), `code/solar_em_gravity.py` (L14, L19) | 3D astrophysical Hill-sphere / heliosphere / virial-halo bubble overlap | None | Fails (`SUPPLIED` 3D astrophysics) |
| 11-12 | `code/mass_decomposition.py` (L75-93), `code/poincare_Cr_no_surgery.py` (L8, L52) | Spherical completion check (phase-free); `C(r)` Ricci flow vs 3-sphere surgery | None | Fails (no sphere derivation / `SUPPLIED` PDE) |
| 13 | `theory/spherical_promotion_2026-12-08.md` (L28-36) | 32-step ring (`1024*(Hc/8)`); two shells `R=32`, gap 62, depth `h=1`, lens `4*Hc*32*1` | `A_EGT = 1024*(Hc/8) = 4*Hc*32*1 = 128*Hc` | Fails (`SUPPLIED` 3D cap, `R=32`, `h=1`, `Hc*rho/2`) |
| 14 | `theory/two_rocks_core_derivation_2026-12-08.md` (L6, L43-58, Sec 8) | Spherical phase `Hc*rho/2`; audits `256*(Hc/8)` & `2*Hc*64` | `256*(Hc/8)` quarantined; `A_EGT -> B_res` open | Fails (already quarantined/open) |
| 15 | `theory/aegt_*_recalculation_2026-12-09.md` (L1, L17-23) | Two-sphere overlap recalculation: `1024*(Hc/8) = 128*Hc` vs canon | `A_EGT = 128*Hc` vs `400 + 23/10`; `B_res` H-4 open | Fails (`SUPPLIED` 3D overlap & 32-step ring) |
| 16 | `theory/cmb_bubble_overlap_2026-12-09.md` (L41, L46, L116) | CMB bubble overlap using two radius-32 shells, depth 1, contact patch `4*Hc*32*1` | Uses `4*Hc*32*1 = 128*Hc` lens (L41, L46) & C6 1024-pairing link (L116); both supplied/not derived | Fails (`SUPPLIED` 3D two-shell lens & ring) |
| 17 | `theory/horizon_compression_ratio_2026-12-09.md` (L17, L191-194) | Horizon compression + 64-step ringdown phase walk (`Z_kernel = 3/2`, MISS) | None (does not compare `A_EGT` against compaction) | Fails (`SUPPLIED` 64-step ring & Kerr data) |
| 18-20 | `theory/maxwell_strip_{gauss,induction,lorentz}_2026-12-09.md` (L34, L111-154) | Maxwell strips under spherical kernel; `4*Hc*rho^2` un-derived; `B`/Lorentz ejected | Note `256*(Hc/8)` quarantined | Fails (`SUPPLIED` spherical kernel & `4*Hc*rho^2`) |
| 21-22 | `theory/schwarzschild_reduction_2026-12-09.md` (L146), `theory/separation_boundary_2026-12-09.md` (L18) | Spherical shell count-balance Schwarzschild reduction; count-only boundary | None | Fails (`SUPPLIED` shell map / boundary rules) |
| 23-24 | `theory/sphere_discrete_integration_2026-12-09.md` (L18-30, L242), `theory/sphere_generative_vs_metaphorical_2026-12-09.md` (L9, L44) | 64-step angular frame sum (lens-cap integer prediction fails); generative vs metaphorical survey | Cite `1024` pairings / `4*Hc*rho^2 = 128*Hc` | Fails / survey only |
| 25-27 | `theory/level5_ring_2026-12-10.md` (L195), `theory/level7_area_measure_2026-12-10.md` (L108), `theory/level8_sphere_2026-12-10.md` (L127) | Ordered count-only pipeline: `64`, `4*Hc*rho^2`, and `S^2` all EJECTED | L7 RC-7-2 & L8 RC-8-4: `A_EGT` (`128 = 2^7`) not derived; `B_res`, `kappa` open | Count-only ejection runs (no base sphere) |
| 28-31 | `theory/{all_scales_expansion,fractional_transfer_model,lattice_emergence_test,ring_propagation_lattice}_2026-12-11.md` | Lattice expansion (closure killed), fractional ring asymmetry, 41 rational `S^2` vectors, colliding rings (residue 0) | None | Fails (`SUPPLIED` lattice/`S^2`) / null |
| 32-34 | `theory/two_beat_cycle_2026-12-12.md` (L10), `theory/cylinder_oscillation_2026-12-14.md` (L10), `theory/large_body_threshold_2026-12-14.md` (L10) | Two-beat reflection, cylinder+oscillation (sphere not derived, 48 empties stay), large-body saturation `N*` | No target chased (`N*` tested vs `A_EGT` in #41) | Fails (`SUPPLIED` `Z^3` lattice & rules) |
| 35 | `theory/return_path_2026-12-14.md` (L10-13, L94, L111) | Closed-walk return path on `Z^3`: leading degree-2, NO site-shell closure, NO R4 contact | Explicitly records `A_EGT` slot as not shifted (L94) and `SUPPLIED` S8 (L111) | Fails (`SUPPLIED` `Z^3` & S8 strengths) |
| 36-37 | `theory/address_seam_2026-12-17.md` (L23), `theory/flipped_burden_2026-12-17.md` (L18, L44, L67) | Transaction-as-sphere (forest, 1-cells only); `2^k` shell/volume (`d=1..6`, all fail), 0 forest 4-cycles | `A_slot = 2N - 2` only at unselected `N = 202` (max selected 12; E10 EJECTED) | Fails (`N = 202` unselected; stays `SUPPLIED`) |
| 38 | `theory/layered_rebuild_2026-12-17.md` (L5, L19-29) | Establishes P1 to P6 + Two Rocks floor; merge histories are `1 + 2m` binary trees | None (notes B4 flat vs spherical conflict L26) | Floor definition only (no sphere derived) |
| 39 | `theory/sphere_collision_contact_2026-12-17.md` (L13-22, L50-72) | Cold run: P6 sphere EJECTED (`V-E=1`); 32 colliding-sphere contact families incl. octahedral `4k^2+2` | `A_contact` (`400 + 2`) EJECTED as parameter-free (J2; `k = 10` unselected) | Fails (`SUPPLIED` X1-X7 incl. 3D, octahedron, `k=10`) |
| 40-41 | `theory/sweep_gravity_2026-12-17.md` (L48), `theory/oriented_binder_successor_2026-12-22.md` (L54) | Gravity G2/G3 (`r^2 <= k` ball merge); oriented-lock roundness null N2 & Check (3) `N*` + 7 families | DEAD END vs `A_EGT`: 0 hits for `N*` & 7 families (E8 EJECTED) | Fails (`SUPPLIED` `Z^3`, lock S3, `1/R` X6) |

### 2B. Local-Only `/workspace/egt_audit/` Runs (28 runs, grouped) & External Repos (7 entries)

| Group / Source | Paths (cited lines in `sphere_inventory_verified.csv`) | Verified Geometry / Scope | Constant Link (`A_EGT` / `B_res` / `kappa`) | Base Survival |
|---|---|---|---|---|
| `local`: 6 `rederive_2026-12-10` strips | `aegt_*_rederived`, `cmb_overlap_rederived`, `horizon_compression_rederived`, `maxwell_trio_rederived`, `schwarzschild_rederived`, `sphere_integration_rederived` | t97u count-only re-derivations ejecting continuous `S^2`, metric, and supplied rings | Eject canon `A_EGT`, `1024*(Hc/8)`, `4*Hc*32*1` lens, and `128*Hc` as counts | Count-only ejection audits (0 derivations) |
| `local`: 6 `hinges/` strips | `aegt_bridge`, `delta`, `c1_half_wave`, `c2_gform_exponent`, `info_capacity`, `lambda_provenance` | Strip `A_EGT -> B_res`, gap, `Omega_m=1/Hc`, `G` exponent, Bekenstein info cap, `1/1000` prefactor | `A_EGT -> B_res` EJECTED; `637/1000 != 2/Hc`; gap is fit residual; info-bound EJECTED | Hinge ejection audits (0 derivations) |
| `local`: 4 Dec 7-9 spherical tests | `band_bubble_overlap`, `double_slit_spherical`, `spherical_h_fe`, `spherical_phase_walk` (+ `pass2`) | Bubble-band null, double-slit `Hc/8` cap, H-to-Fe 3D `128*Hc` readings, pulsar/solar phase walk (Pass 1 & 2) | Compare `256*(Hc/2)` vs `1024*(Hc/8)` vs `4*Hc*(sqrt(32))^2`; `B_res` untested; not derivable | Fails (`SUPPLIED` 3D sphere, caps, maps) |
| `local`: Ricci & pre-spherical strips | `ricci_flow_check_2026-12-19/SUMMARY.md`, `maxwell_bare_strip/strip.md` | Numerical Ricci flow on compact `S^3` vs `R^3`; TEM-15 bare-transfer Maxwell strip | None | Fails (`SUPPLIED` `S^3` PDE) / bare strip |
| `local`: draft, suite, SI, sweep, firmware | `horizon_compression` draft, `cosmic_suite_spherical`, `si_strip_check`, `sweep_negatives` (A & B), `teensy_phase_audit` | Spherical completion summary, SI-strip check, 0-60 Hz pull-down sweeps, Teensy firmware audit | Ringdown `-1/A_EGT` asserted; SI-strip logs `4/16`, `128*Hc`, and supplied `B_res` | Fails (`SUPPLIED` phase law / SI / bench) |
| `local`: 3 pre-seal stubs | `cylinder_sphere_audit_2026-12-17/PRESEAL.md`, `gaps_2026-12-10/gap_b_radius` & `gap_c_area_measure` | Unfinished pre-seals / rule files (gaps superseded by Levels 5-8) | `cylinder_sphere_audit` L14 notes `A_EGT` is SUPPLIED, not a closing mechanism | Pre-seal stubs only |
| `AxionResonanceLabs` (2 files) | `1_Qubit:experiment.py` (L34), `Alex-Verus:alex_verus_kernel.py` (L42, L51) | Standard Bloch helper; `16*16=256` dim times `Hc/2` measure | `A_EGT = 256*(Hc/2) = 128*Hc`; `B_res` explicitly labeled calibrated | Fails (`SUPPLIED` 256, `Hc/2`, calibrated `B_res`) |
| `Playground` (2 notes) | `gravity-sphere/README.md` (L10), `notes/2026-12-10_gravity-sphere-target.md` (L20) | Open research target: black-hole compaction for latitude-ring shrink rule | None (explicitly notes `S^2` and `4*Hc*rho^2` not derived) | Open target notes only |
| `claude-memory` (3 entries) | `derivation_aegt_*_connector.md` (L36, L52), `journal.md` (L3384), `journal/2026-08.md` (L646) | `A_EGT`/`B_res` pedigree; 2026-12-07 `Hc*rho/2` config note; 2026-08 Hill-sphere overlap | Records `128*Hc` as later AI fit & `B_res` calibrated later | Pedigree / config / journal notes only |

**Inventory takeaway:** Across **76** verified prior substantive entries, **100%** of constructive sphere/ring/lens/contact runs require `SUPPLIED` extras beyond P1 to P6 + Two Rocks, while the remaining entries are pure count-only ejection audits or target/pedigree/survey notes. **Zero (0/76)** derive, select, or constrain `A_EGT`, `B_res`, or `kappa` from P1 to P6 + Two Rocks alone.

## 3. Verdict

- **Overall verdict (`DERIVED`):** **NO** — unchanged. No sphere, sphere-collision, ring-contraction, or spherical contact geometry derived solely from P1 to P6 plus the Two Rocks mechanism produces, selects, or constrains `A_EGT`, `B_res`, or `kappa` (both under P4 as written `Hc*r/4` and under the doubled spherical phase rate `Hc*r/2`).
- **Constant status (`EMPIRICAL INPUT`):** `A_EGT`, `B_res`, and `kappa` all remain `EMPIRICAL INPUT`.
- **Exact break:**
  1. Real P1 + P2 + P3 closes a unit circle `S^1` (`a0^2 + a1^2 = 1`), and complex P1 + P3 modulo global `U(1)` phase closes a unit Bloch 2-sphere `S^2` (`u^2 + v^2 + w^2 = 1`, conditional on complex amplitudes and relative-phase handout X1). Both live in dimensionless state space at fixed radius `1`, with **zero** 3D spatial embedding, **zero** physical radius `R != 1`, and **zero** multi-sphere contact threshold.
  2. P6 binary trees satisfy `V - E = 1` (acyclic) and leaf-glued double trees have Euler characteristic `chi = 1 != 2`, so P6 closes no spatial 2-sphere without a `SUPPLIED` extra face-closure rule.
  3. Every verified prior link to `A_EGT` (`256 * (Hc/2)`, `1024 * (Hc/8)`, `4 * Hc * (sqrt(32))^2`, `4 * Hc * 32 * 1`, `kilogram-loop` `8 / 4 / 16`, `A_slot = 2N - 2`, octahedral `4k^2 + 2`, and large-body `N*`), `B_res` (0 geometric derivations found), and `kappa` (`2/Hc` vs `1/2`) breaks under restriction to P1 to P6 + Two Rocks.

## 4. Positives (DERIVED from Base Layer)

1. **Unit circle `S^1` from real P1 + P2 + P3 (`DERIVED`):** Real normalized P1 states satisfy `a0^2 + a1^2 = 1` with exact rational parameterization `((1 - t^2)/(1 + t^2), 2t/(1 + t^2))` preserved by P2 rotations `R(theta)`.
2. **Conditional unit Bloch 2-sphere `S^2` (`DERIVED`, conditional on complex P3 + global phase quotient):** For `(amp_0, amp_1)` in `C^2` with `|amp_0|^2 + |amp_1|^2 = 1`, Bloch coordinates `(u, v, w)` satisfy `u^2 + v^2 + w^2 = 1` identically, invariant under `U(1)` global phase.
3. **Exact P6 tree & leaf-glued Euler invariants (`DERIVED`):** Every P6 full binary tree with `N` internal nodes has `V = 1 + 2N`, `E = 2N`, `V - E = 1`; gluing two copies along their `N + 1` leaves gives `V = 3N + 1`, `E = 4N`, `F = N`, `chi = 1 != 2` (checked `N = 1..100`).
4. **Exact P6 shell growth vs 3D L1 sphere (`DERIVED` in this record's exact script):** `2^8 = 256 < 4*8^2 + 2 = 258`, while `2^r > 4r^2 + 2` for every `r >= 9` (verified `r = 9..40`).
5. **Exact P4 phase landmarks (`DERIVED`):** Under P4 as written `phi(r) = Hc * r / 4`, quarter-turn `Hc/2` lands at `r = 2` (not `r = 1`), half-turn `Hc` at `r = 4`, and full turn `2*Hc` at `r = 8`. (Under the doubled spherical rate `Hc*r/2`, these move to `r = 1`, `2`, `4`.)
6. **Exact `S^1` and Bloch `S^2` projection averages (`DERIVED`):** On unit `S^1`, `mean(|cos|) = 2/Hc` (invariant under doubling the phase rate) and `RMS(cos) = 1/sqrt(2)`. On unit Bloch `S^2`, `mean(|cos|) = 1/2` and `RMS(cos) = 1/sqrt(3)`. Exact ordering: `1/2 < 1/sqrt(3) < 2/Hc < 637/1000 < 1/sqrt(2)`.
7. **Exact algebraic equivalence of all `128 * Hc` ring/lens/area forms (`DERIVED`):** `256 * (Hc/2) = 1024 * (Hc/8) = 4 * Hc * 32 * 1 = 4 * Hc * (sqrt(32))^2 = 2 * Hc * 64 = 128 * Hc`, with exact rational bracket `400 + 2 + 12/100 < 128 * Hc < 400 + 2 + 13/100` and `400 + 23/10 - 18/100 < 128 * Hc < 400 + 23/10 - 17/100`.

## 5. Dead Ends (Primary Nulls, Successor Branches, and Doubled-Rate Check)

### Primary Null N-G0: Spatial 3D sphere or two-sphere contact geometry from P1 to P6 + Two Rocks
- **Branch G1 (P6 binary trees and leaf-glued double trees) — DEAD END:** `V - E = 1` and `V - E + F = 1 != 2` for all `N = 1..100`; reaching `chi = 2` requires a `SUPPLIED` extra face closure rule.
- **Branch G2 (Spatial embedding, radius `R != 1`, and contact threshold) — DEAD END:** Base equations have zero spatial coordinates and zero derivative with respect to any external spatial radius `R_sp`; no two-sphere separation `d = 2R` or intrusion depth `h` exists without `SUPPLIED` 3D embedding.
- **Branch G3 (Spherical phase rate `Hc*rho/2` and ring-shrink rule) — DEAD END:** Replacing P4's `Hc*r/4` with `Hc*rho/2` and inserting prefactor `1/1000` are `SUPPLIED` extras relative to P4 as written; count-only accumulation yields a graded cylinder/triangle with no latitude-ring shrink rule.
- **Branch G4 (P6 tree shells vs `Z^d` shell/volume readings and forest 4-cycles) — DEAD END:** In `theory/flipped_burden_2026-12-17.md` line 18, reading tree level size `2^k` as shell `R^(d-1)` or volume `R^d` against the Newton exponent `d - 2` fails for every `d = 1..6`, and strict merge-history forests contain zero 4-cycles across 3,038 histories (`N = 2..5`). Independently, this record's exact script confirms P6's exponential shell `2^r` exceeds the 3D L1 sphere `S_3(r) = 4r^2 + 2` for all `r >= 9` (verified `r = 9..40`). (`theory/layered_rebuild_2026-12-17.md` does not contain the `2^r` vs `Z^d` L1 comparison; it establishes the P1 to P6 + Two Rocks floor and proves merge histories are `1 + 2m` binary trees.)

### Primary Null N-A: Base sphere/contact geometry producing, selecting, or constraining `A_EGT`
- **Branch SA1 (Unit `S^1` and `S^2` invariants) — DEAD END:** All unit-sphere invariants (`2*Hc`, `Hc`, `4*Hc`, `(4/3)*Hc`, `chi = 2`) are strictly below `13`, far below `400`, and impose no inequality or relation constraining `A_EGT`.
- **Branch SA2 (Verified `128 * Hc` ring-contraction, lens, and sphere-area links) — DEAD END:** All five verified geometric routes — `256 * (Hc/2)` (`PROBABILITY_WEIGHTS.md` L10, L26-28; `REDSHIFT_EXCESS.md` L36; `alex_verus_kernel.py` L42; `double_slit_spherical/REPORT.md` L18), `1024 * (Hc/8)` (`spherical_promotion_2026-12-08.md` L34; `aegt_*_recalculation_2026-12-09.md` L17; `cmb_bubble_overlap_2026-12-09.md` L116; `cosmic_em_gravity.py` L1191-1199), `4 * Hc * 32 * 1` (`spherical_promotion_2026-12-08.md` L36; `cmb_bubble_overlap_2026-12-09.md` L41, L46), `4 * Hc * (sqrt(32))^2` (`cosmic_em_gravity.py` L1194; `spherical_h_fe/SPHERICAL_H_FE_REDERIVATION.md` L49-56), and `2 * Hc * 64` (`two_rocks_core_derivation_2026-12-08.md` L56) — equal `128 * Hc` identically. Every one fails base restriction on multiple `SUPPLIED` extras: unselected discretization/ring size (`16`, `32`, `64`, `256`, `1024`), unselected radius (`R = 32` or `rho = sqrt(32)`, unforced under P5), `SUPPLIED` 3D Euclidean area `4*Hc*R^2` or cap `4*Hc*R*h`, or `h = 1` quarter-turn relative to P4 as written (`r = 2`). (In addition, `PROBABILITY_WEIGHTS.md` L24 states `cos(Hc/2) = 1/2`, whereas exact `cos(Hc/2) = 0`.) Even with all extras, `128 * Hc` misses `400 + 2` by strictly more than `12/100` above and misses canon `400 + 23/10` by strictly more than `17/100` below.
- **Branch SA3 (Octahedral geodesic contact count `4k^2 + 2` at `k = 10`) — DEAD END:** Requires `SUPPLIED` 3D space, octahedral family choice, and unselected index `k = 10`, and misses canon `400 + 23/10` by `3/10`.
- **Branch SA4 (Large-body contact threshold `N*` and 8 contact-count families, `oriented_binder_successor_2026-12-22.md` Sec 4) — DEAD END:**
  - Saturation cap `N* = n_coh * L^3` (`n_coh = min(4, k - 1)/4`, tested `k = 2..12`, `L = 1..20`) has **0** hits on canon `400 + 23/10` (in lowest terms `400 + 23/10` has denominator `10`, divisible by `5`, whereas the denominator of `N*` divides `4`) and **0** hits on integer `400 + 2` (since `400 + 2 = 2 * 3 * 67` is squarefree, no cube `L^3` with `L >= 2` divides it, and at `L = 1`, `N* <= 1`).
  - Across 8 contact-count families, **0** hit canon `400 + 23/10` (all integer-valued, whereas `400 + 23/10` has denominator `10`). On integer `400 + 2`: 6 families have **0** hits in their tested ranges and universally over all positive integers — `k(k - 1)` (tested `k = 1..50`; `20*19 = 380 < 400 + 2 < 420 = 21*20`), `4m` (tested `m = 1..199`; `(400 + 2) mod 4 = 2 != 0`), `4m^2` (tested `m = 1..50`; `(400 + 2) mod 4 = 2 != 0`), `6L^2` (tested `L = 1..50`; `(400 + 2)/6 = 67` is prime, not a square), `10k^2 + 2` (tested `k = 1..50`; `((400 + 2) - 2)/10 = 40` is not a square), and `Z^3` lattice balls minus origin `B(R^2) - 1` tested at every integer `R^2 = 1..50` (nearest consecutive squared radii give `388` at `R^2 = 20` and `436` at `R^2 = 21`; because `B(R^2) - 1` is nondecreasing in `R^2` and every `x^2 + y^2 + z^2` is an integer, the straddle `388 < 400 + 2 < 436` proves 0 hits for all real `R > 0`). The remaining 2 families hit `400 + 2` only at unselected indices: octahedral `4k^2 + 2` at `k = 10` and tree edges / contact slot `2N - 2` at `N = 202`.
- **Branch SA5 (Verified `kilogram-loop.md` phase-step values `8`, `4`, `16`, lines 63 to 65) — DEAD END:** Under `2*Hc/(Hc/4) = 8`, `2*Hc/(Hc/2) = 4`, and doubled `16`, all three values are strictly below `17` (less than `1/25` of `400 + 2`), match none of the three `A_EGT` targets, and depend on an asserted phase-step definition absent from P1 to P6 + Two Rocks.
- **Branch SA6 (Verified contact slot `A_slot = 2N - 2`, `address_seam_2026-12-17.md` D21/E10 & `flipped_burden_2026-12-17.md` L44, L67) — DEAD END:** For integer `N >= 1`, `2N - 2` is an even integer; it hits `400 + 2` only at `N = 202`, which lies strictly outside the floor's selected integer set `{2, 3, 4, 6, 8, 12}` (maximum `12`), and it can never equal `400 + 23/10` (denominator `10`) or `128 * Hc` (transcendental).
- **Outcome for `A_EGT`:** Does **NOT produce**, **NOT select**, and **NOT constrain** `A_EGT`.

### Primary Null N-B: Base sphere/contact geometry producing, selecting, or constraining `B_res`
- **Branch SB1 (Dimensional and unit-scale invariance of `S^1` / `S^2`) — DEAD END:** Both state manifolds are dimensionless `(0, 0, 0, 0)` with zero derivative under magnetic-unit rescaling `B -> s * B` (`s > 0`); no fT value or bound can follow.
- **Branch SB2 (Dimensionless unit `S^2` area `4*Hc` vs `75611/6250`) — DEAD END:** `4*Hc` exceeds `75611/6250` by strictly more than `468/1000`, `75611` is prime, and no base rule connects `B_res` to `S^2` area.
- **Branch SB3 (Audit of prior sphere/contact links to `B_res`) — DEAD END (NONE FOUND):** Across all **76** verified prior entries in `sphere_inventory_verified.csv`, **zero** prior sphere or contact runs derive `B_res` geometrically. Every mention either records the bridge as open/ejected (`two_rocks_core_derivation_2026-12-08.md`, `aegt_*_recalculation_2026-12-09.md`, `level8_sphere_2026-12-10.md`, `hinges/aegt_bridge/aegt_bridge_2026-12-09.md`) or imports `B_res` as a supplied/calibrated input (`derive_triadic_force.py`, `alex_verus_kernel.py` L51, `si_strip_check/REPORT.md` L53, `derivation_aegt_*_connector.md` L52-54).
- **Outcome for `B_res`:** Does **NOT produce**, **NOT select**, and **NOT constrain** `B_res`.

### Primary Null N-K: Base sphere/contact geometry producing, selecting, or constraining `kappa`
- **Branch SK1 (Unit `S^1` vs Bloch `S^2` projection averages) — DEAD END:** Moving from `S^1` (`mean(|cos|) = 2/Hc`) to Bloch `S^2` (`mean(|cos|) = 1/2`) moves strictly *away* from `637/1000` (`1/2 < 1/sqrt(3) < 2/Hc < 637/1000 < 1/sqrt(2)`; exact gaps `3/10000 < 637/1000 - 2/Hc < 4/10000` and `637/1000 - 1/2 > 13/100`). Neither hits `637/1000`, and P1 to P6 provide no rule selecting `S^1` L1-mean over Bloch `S^2` L1-mean or RMS.
- **Branch SK2 (Comparison-geometry higher unit spheres `S^3`, `S^4` — NOT base-derived) — DEAD END:** Evaluated strictly as external comparison geometry (`SUPPLIED`), `mean_{S^d}(|x_1|)` decreases monotonically (`2/Hc > 1/2 > 4/(3*Hc) > 3/8`); every `d >= 2` sphere gives `<= 1/2 < 637/1000`.
- **Branch SK3 (Unit `S^2` spherical-cap fractional area `(1 - cos(theta))/2`) — DEAD END:** Continuous bijection `[0, Hc] -> [0, 1]` constrains nothing without an extra rule fixing `theta`; evaluated at P4's discrete phase steps `Hc*r/4` (`r = 1, 2, 3, 4`), the cap fractions `1/2 - sqrt(2)/4`, `1/2`, `1/2 + sqrt(2)/4`, `1` all differ from both `637/1000` and `2/Hc` by strictly more than `13/100`.
- **Outcome for `kappa`:** Does **NOT produce**, **NOT select**, and **NOT constrain** `kappa`.

### Exact Doubled-Rate Check (`phi_sph(r) = Hc*r/2`, `claude-memory:journal.md` L3366, L3384)
- **Result (`DERIVED` in `sphere_geometry_postreview_check.py`):** Replacing P4's `Hc*r/4` with `Hc*r/2` shifts the quarter-turn from `r = 2` to `r = 1` (and full turn from `r = 8` to `r = 4`), but **leaves the verdict unchanged** for all three constants: (i) the lens `4*Hc*32*1 = 128*Hc` still requires `SUPPLIED` 3D embedding, `4*Hc*R*h`, and unselected `R = 32` (unforced under P5), and still misses `400 + 2` and `400 + 23/10`; (ii) `kilogram-loop` values `4` and `16` stay `< 17 << 400` with an asserted definition; (iii) full-turn `S^1` `<|cos(Hc*r/2)|>` over `[0, 4]` is identically `2/Hc` (rate-invariant), Bloch `S^2` stays `1/2`, and discrete cap fractions `{1/2, 1, 1/2, 0}` at `r = 1..4` all miss `637/1000` by `> 13/100`; (iv) `B_res` stays dimensionless/unit-scale invariant.

## 6. Prediction Scoring (Honest Rescore Against Verified 76-Entry Set)

Note on blindness: only `PRESEAL.md` (10:34:31 EST) was written blind before any source file was read for this task. `PRESEAL_supplement.md` (10:40:39 EST) and `PRESEAL_correction.md` (11:03:15 EST) were written after earlier passes had already read repository and audit sources and are therefore **not blind**. This post-review revision adds no new pre-seal or scored predictions.

### 6A. Initial Blind Seal (`PRESEAL.md`, 2026-12-27 10:34:31 EST)

| ID | Pre-sealed prediction | Verified Outcome | Score |
|---|---|---|---|
| P-S1 | 100% of located substantive prior sphere/contact runs require >=1 supplied extra beyond P1 to P6 + Two Rocks | 100% of *constructive* sphere runs require >=1 extra and 0/76 derive a sphere from the base alone, but pure count-only ejection runs (Levels 5-8, `rederive_2026-12-10`) and target/survey notes do not themselves invoke extra sphere ingredients | **PARTIAL** |
| P-S2 | Base P1 to P3 yields unit `S^1` / conditional Bloch `S^2` (radius `1`), with zero spatial 3D embedding, no `R != 1`, no contact threshold | Confirmed in exact algebra (`sphere_geometry_check.py`, 662 checks) | **PASS** |
| P-S3 | Base sphere/contact geometry neither produces, selects, nor constrains `A_EGT`; prior links fail base restriction | Confirmed across branches SA1 to SA6 and doubled-rate check | **PASS** |
| P-S4 | Base sphere/contact geometry neither produces, selects, nor constrains `B_res`; prior links fail base restriction | Confirmed across branches SB1 to SB3 (0 prior geometric derivations) | **PASS** |
| P-S5 | `mean_{S^2}(|cos|) = 1/2` vs `mean_{S^1}(|cos|) = 2/Hc`; neither equals `637/1000`; no base rule selects one as `kappa` | Confirmed in exact `sympy` integration (branches SK1 to SK3) | **PASS** |
| P-S6 | >=1 prior sphere-run link to `A_EGT`, `B_res`, or `kappa` exists, and 100% fail when restricted to P1 to P6 + Two Rocks | Confirmed (`256*(Hc/2)`, `1024*(Hc/8)`, `4*Hc*32`, `4*Hc*(sqrt(32))^2`, `8/4/16`, `A_slot=2N-2`, `4k^2+2`, `N*`, `2/Hc` all fail base restriction) | **PASS** |

Initial blind seal score: **5 PASS, 1 PARTIAL, 0 FAIL**.

### 6B. Supplement Seal (`PRESEAL_supplement.md`, 2026-12-27 10:40:39 EST — not blind)

| ID | Pre-sealed check (post-`f743a27`, not blind) | Verified Outcome | Score |
|---|---|---|---|
| P-SUP1 | Systematic enumeration across all 7 sources identifies >= 15 distinct substantive sphere/contact runs | **76** verified prior substantive entries in `sphere_inventory_verified.csv` | **PASS** |
| P-SUP2 | 0 newly inventoried runs produce, select, or constrain `A_EGT` from P1 to P6 + Two Rocks alone | Confirmed (0/76 across SA1 to SA6) | **PASS** |
| P-SUP3 | 0 newly inventoried runs produce, select, or constrain `B_res` from P1 to P6 + Two Rocks alone | Confirmed (0/76; 0 geometric derivations of `B_res`) | **PASS** |
| P-SUP4 | 0 newly inventoried runs produce, select, or constrain `kappa` from P1 to P6 + Two Rocks alone | Confirmed (0/76; `2/Hc != 637/1000`, `1/2 != 637/1000`) | **PASS** |
| P-SUP5 | Overall verdict unchanged: all three constants remain `EMPIRICAL INPUT` | Confirmed across all 76 verified prior entries | **PASS** |

Supplement seal score (not blind): **5/5 PASS**.

### 6C. Correction Seal (`PRESEAL_correction.md`, 2026-12-27 11:03:15 EST — not blind)

| ID | Pre-sealed check (post-`68979d6`, not blind) | Verified Outcome | Score |
|---|---|---|---|
| PC1 | Verbatim line-verified rebuild removes false positives/misattributions and surfaces missed links | Confirmed (129/129 verbatim quotes verified; 3 false positives moved to incidental; missed links & local runs added) | **PASS** |
| PC2 | None of `256*(Hc/2)`, `1024*(Hc/8)`, `4*Hc*(sqrt(32))^2`, `8/4/16`, `A_slot = 2N - 2` survives P1 to P6 + Two Rocks restriction | Confirmed in exact `sympy` + `Fraction` checks | **PASS** |
| PC3 | Exact arithmetic: `128*Hc` strictly between `400 + 2` and `400 + 23/10`; `A_slot = 2N - 2` hits `400 + 2` only at `N = 202`; `8/4/16` match no target | Confirmed in exact algebra | **PASS** |
| PC4 | Overall verdict unchanged: `A_EGT`, `B_res`, `kappa` all remain `EMPIRICAL INPUT` | Confirmed | **PASS** |
| PC5 | External & local audit scan separates repo copies from local-only runs with 0 parameter-free derivations | Confirmed (28 local-only runs + 7 external repo entries verified; 0 derivations) | **PASS** |

Correction seal score (not blind): **5/5 PASS**. Combined score: **15 PASS, 1 PARTIAL, 0 FAIL** (blind: **5 PASS, 1 PARTIAL**; non-blind follow-ups: **10/10 PASS**).

## 7. Label Ledger

| # | Claim | Label |
|---|---|---|
| 1 | Two Rocks mechanism and P1 to P6 (`code/two_rocks_silicon.py` lines 7 to 12) | SUPPLIED (BASE POSTULATE) |
| 2 | Unit circle `S^1` from real P1 + P2 + P3, and unit Bloch `S^2` from P1 + P3 conditional on complex amplitudes and global `U(1)` phase quotient | DERIVED |
| 3 | P6 tree and leaf-glued Euler characteristic `chi = 1 != 2`, exponential shell growth `2^r > 4r^2 + 2` (`r >= 9`), and P4 quarter-turn at `r = 2` under P4 as written (`r = 1` under doubled rate `Hc*r/2`) | DERIVED |
| 4 | Exact `S^1` (`2/Hc`, `1/sqrt(2)`) and conditional Bloch `S^2` (`1/2`, `1/sqrt(3)`) projection moments, plus P4-step spherical-cap fractions (both rates) | DERIVED |
| 5 | Exact algebraic equivalence of `256*(Hc/2)`, `1024*(Hc/8)`, `4*Hc*32*1`, `4*Hc*(sqrt(32))^2`, `2*Hc*64` to `128*Hc`, exact bracket `400 + 2 < 128*Hc < 400 + 23/10`, and `Z^3` ball straddle `388 < 400 + 2 < 436` (`R^2 = 20, 21`) | DERIVED |
| 6 | Base-only sphere/contact geometry does not produce, select, or constrain `A_EGT`, `B_res`, or `kappa` under either P4 as written or doubled rate `Hc*r/2` (branches G1 to G4, SA1 to SA6, SB1 to SB3, SK1 to SK3) | DERIVED |
| 7 | Higher-dimensional comparison manifolds `S^3` (`4/(3*Hc)`) and `S^4` (`3/8`), plus prior sphere-run extras (3D embedding, `Hc*rho/2`, ring sizes `16/32/64/256/1024`, `R=32`, `sqrt(32)`, `h=1`, `k=10`, `N=202`, `1/1000` prefactor, extra face closure, relative-phase handout X1) | SUPPLIED |
| 8 | Recorded comparison targets `A_EGT`, `B_res`, and `kappa` | EMPIRICAL INPUT |
| 9 | Claims that P6 alone closes a 2-sphere, or that base-only sphere/contact geometry derives `A_EGT`, `B_res`, or `kappa` (including `256*(Hc/2)`, `1024*(Hc/8)`, `4*Hc*(sqrt(32))^2`, `h = 1` as quarter-turn under P4 as written (`Hc*r/4`), `8/4/16`, `A_slot = 2N - 2`, and large-body `N*`) | EJECTED |

Ledger counts: **5 DERIVED**, **1 SUPPLIED (BASE POSTULATE)**, **1 SUPPLIED**, **1 EMPIRICAL INPUT**, **1 EJECTED**. Zero open items.

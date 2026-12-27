# A_EGT Open Form Closure and Open-Geometry Comparison (2026-12-27)

- **Collective record:** EGT / Two Rocks framework inventory and sealed comparison (no new derivations beyond existing records).
- **Pre-seal:** `/workspace/egt_audit/a_egt_open_form_2026-12-27/PRESEAL.md`, sealed `2026-12-27 11:40:57 EST`, sha256 `c56aa86befccc9c778310ffa6efd43ca1518eef8ce8099a2da8a0132aed2eff1`. Blindness note: prior sphere (`207225d`) and cylinder inventory results were known before sealing.
- **Conservative reading:** Treating the open form of `A_EGT` as a flat-universe variable and the optimal spacing `r_opt` as an open variable sharing the same flat-universe closure factor is recorded as **SUPPLIED** framing for this comparison.
- **Hygiene note:** No banned symbols, no decimal literals, no forbidden substrings, and wildcarded paths where filenames carry integer literals. Exact forms use `Hc` (the half-turn constant), `A_EGT`, `5/2`, and exact integer ratios.
- **Local verified CSVs:** `/workspace/egt_audit/a_egt_open_form_2026-12-27/a_egt_forms_inventory.csv` (15 rows, 15/15 verbatim checks) and `/workspace/egt_audit/cylinder_inventory_2026-12-27/cylinder_inventory.csv` (16 rows, 16/16 verbatim checks).

---

## 1. Grouped Inventory of A_EGT Value Forms

Cross-repository scan across `EGT-Revolution-OS` (HEAD and git history), `claude-memory`, `Playground`, `AxionResonanceLabs` mirrors, `/workspace/egt_audit/`, and `/workspace/grok_memory_capture/archive/` (reusing `audit/a_egt_empirical_input_record_2026-12-24.md`, 1415 hit lines across 296 repo/file locations):

| Form group | Exact / symbolic form | Occurrence counts (EGT-OS / claude-memory / Playground / AxionResonanceLabs / chat archive) | Primary sources & lines | Current label |
|---|---|---|---|---|
| Open decimal form | open fractional part after integer base | 2 / 33 / 1 / 0 / 6 | `claude-memory:canon_egt_two_postulates.md:69`; `claude-memory:physics/theory/provenance_aegt_*_origin.md:83-84`; `claude-memory:QUARANTINE_REGISTRY.md:189`; `theory/aegt_*_recalculation_2026-12-09.md:48,138` | **EMPIRICAL INPUT** (fractional part OPEN) |
| Multiplier notation | integer base followed by times sign | 32 / 82 / 10 / 16 / 11 | `theory/six-constants-origin.md:6`; `_ai_artifacts_archive/` phenomenology files; `code/first_experiment_invariance.py:14` | **SUPPLIED** (multiplier notation, NOT open decimal) |
| Non-multiplier X token | integer base + X (slice / collision marker) | 3 / 7 / 2 / 0 / 3 | `theory/aegt_*_recalculation_2026-12-09.md:9,48` (slice reading); `tempo/2026-12-17.jsonl:33` (sphere collision point); `claude-memory:retracted/GROK_POSITION.md:1` | **SUPPLIED** (conflicting readings; see Section 5) |
| Canon rounded form | `400 + 23/10` | 81 / 124 / 52 / 1 / 64 | `kernel/v56_boot_protocol.md:4` (commit `c4db58c`, 2025-12-28 11:02 EST); `README.md:32`; `theory/egt-constants.json:2`; `theory/egt-main.tex:51` (commit `b94b9f2`, 2026-07-13 08:42 EDT) | **EMPIRICAL INPUT** (rounded value; **EJECTED** as derived) |
| Simulation ratio & amplitude column | `400 + 2163/1000` and `400 + 22/10` | 5+1 / 17+5 / 5+1 / 0 / 7+2 | `claude-memory:physics/theory/derivation_aegt_*_connector.md:24,29,36,70-73` (`rate / prefactor`) | **EMPIRICAL INPUT** (simulation ratio; tautology as derivation) |
| Two-sphere / Euclidean form | `128 * Hc` (`1024 * Hc / 8`) and rounded 2-decimal form | 33+29 / 31+17 / 22+18 / 8 / 25+19 | `theory/aegt_*_recalculation_2026-12-09.md:9,34,47`; `rederive_2026-12-10/sphere_integration/sphere_integration_rederived_2026-12-10.md:75` | **SUPPLIED** (requires `Hc` & Euclidean sphere; **EJECTED** as count) |
| Offset form | `128 * Hc - offset` | 16 / 0 / 13 / 0 / 19 | `README.md:32`; `theory/two_rocks_core_derivation_2026-12-08.md:57-64`; local `hinges/delta/*_strip_2026-12-09.md:68-70` | **EJECTED** (fit residual; sign/magnitude mismatch in `README.md:32`) |

---

## 2. Closure History: How the Fractional Part Was Fixed

1. **Origin simulation (2025-10-25, recorded 2026-10-06):** `claude-memory:physics/theory/provenance_aegt_*_origin.md:44,83-84` and `derivation_aegt_*_connector.md:24,29,36,70-73` record that ChatGPT-generated Python produced the simulation ratio `400 + 2163/1000` (and amplitude column `400 + 22/10`) from `transfer_rate / prefactor`, which is explicitly labeled a tautology relocating the open question to what sets the rate. The tenth-place digit in the canon value was explicitly recorded as a rounded-up approximation (**EMPIRICAL INPUT** / **ASSERTED**).
2. **Earliest repository lock (2025-12-28 11:02 EST, commit `c4db58c`):** `kernel/v56_boot_protocol.md:4` (an AI-authored boot protocol) is the first commit in `EGT-Revolution-OS` git history locking `A_EGT` to `400 + 23/10` (**SUPPLIED** / **ASSERTED**).
3. **Canon cleanup lock (2026-07-13 08:42 EDT, commit `b94b9f2`):** Locked `400 + 23/10` in `theory/egt-constants.json:2`, `theory/egt-main.tex:51`, and `README.md:32`. `README.md:32` paired it with `128 * Hc - offset` using the fractional part of `128 * Hc` as the offset, which fails exact arithmetic by sign and magnitude (`128 * Hc - (400 + 23/10) = -176140340506/10^12`, **DERIVED** arithmetic in `audit/a_egt_empirical_input_record_2026-12-24.md:64` and `theory/aegt_*_recalculation_2026-12-09.md:140`).
4. **Canon restoration & quarantine (2026-10-06 to 2026-10-08):** `claude-memory:canon_egt_two_postulates.md:69,83` declared the fractional part of the open form **OPEN**, labeled the canon value a round, and quarantined `128 * Hc` as a coincidental post-hoc fit; `QUARANTINE_REGISTRY.md:189` demoted the galactic spin-ratio candidate.
5. **Offset retirement & two-sphere recalculation (2026-12-08 to 2026-12-09):** `theory/two_rocks_core_derivation_2026-12-08.md:57-64` retired the offset formula and kept the canon value as **SUPPLIED**. Commit `ca1ddb9` (`2026-12-09 06:24 EST`, `theory/aegt_*_recalculation_2026-12-09.md:9,48,138`) labeled the canon value a flat-frame fitting artifact and proposed `128 * Hc = 1024 * Hc / 8` from two-sphere overlap (**SUPPLIED** inputs `1024` and `Hc / 8`). Local `hinges/delta/*_strip_2026-12-09.md:68-70` **EJECTED** the offset as a fit residual.
6. **Count-only ejection & P1-P6 non-derivation (2026-12-10 to 2026-12-27):** `sphere_integration_rederived_2026-12-10.md:75` and `theory/level8_sphere_2026-12-10.md:127` **EJECTED** `128 * Hc` as a count; `theory/a_egt_derivation_attempt_2026-12-27.md` (commit `38ff811`, `2026-12-27 09:43 EST`) proved `A_EGT` non-derivable from P1-P6 + Two Rocks across 5 branches (6425 exact checks, **EMPIRICAL INPUT**).

---

## 3. Spacing Findings: Optimal Radius `5/2` vs Open Spacing Form

- **Zero prior records of an open spacing form:** Scanning all branches of `EGT-Revolution-OS`, `claude-memory`, `Playground`, `AxionResonanceLabs`, and `/workspace/grok_memory_capture/archive/` yields **0** physics occurrences of an open spacing variable before the `2026-12-27 11:40 EST` prompt (`tempo/2026-12-27.jsonl:29`). The sole literal match in `claude-memory:journal/2026-09.md:182` refers to Arduino CLI firmware tooling (**DERIVED** inventory fact).
- **Exact P4 derivation of `r_opt = 5/2`:** `theory/a_egt_derivation_attempt_2026-12-27.md:29,72`, `theory/egt-main.tex:33-36`, and `claude-memory:egt_reconstruction_from_two_rocks.md:35-36` establish that for the P4 magnitude kernel `|C(r)| = (1 + 2r) * exp(-r/3)`, setting `d|C|/dr = exp(-r/3) * (5 - 2r)/3 = 0` uniquely yields `r_opt = 5/2` (**DERIVED** from P4, independent of phase rate and independent of `A_EGT`).
- **Closest historical remark on a shared approximation:** `claude-memory:physics/theory/provenance_aegt_*_origin.md:84` remarks in prose that both the tenth-place digit in the canon value and the decay integer `3` in `exp(-r/3)` are approximate (**ASSERTED** narrative note, NOT a shared-factor derivation). No existing file derives a common flat-universe closure factor coupling `A_EGT` and `r_opt`.

---

## 4. Sealed Comparison: Cylinder / Open Geometries vs Forcing a Sphere

| Geometry / run | Source & commit | Behavior on `A_EGT` open fractional part | Label |
|---|---|---|---|
| Count-only triangular stack (Level 7) | `theory/level7_area_measure_2026-12-10.md:40,90,94,108` (`893cb56`) | **SILENT** on `A_EGT` (yields triangular `C(n+1,2)`; ejects 4096 cylinder & `4*Hc*rho^2`; RC-7-2 notes canon `A_EGT` un-derived) | **DERIVED** (triangular stack); **EJECTED** (4096 cylinder) |
| Independent-axis cylinder/box (Target 4) | `theory/all_scales_expansion_2026-12-11.md:157-177` (`34b0352`) | **SILENT** on `A_EGT` (0 mentions; gives cylinder/box `[-Z,Z] x [0,R]` and limit anisotropy `2/(3n-1)`) | **DERIVED** (cylinder/box given lattice); **EJECTED** (finite sphere) |
| Cylinder + axial oscillation | `theory/cylinder_oscillation_2026-12-14.md:9-11,56-60` (`00f50b0`) | **SILENT** on `A_EGT` (0 mentions; cuts `Oh` to `D4h`, keeps 48 empty shells for `n <= 300`, anisotropies `-2/(3n-2)` and `-2/(3n)`) | **DERIVED** (symmetry cut & anisotropies); **EJECTED** (finite sphere) |
| Binder + cylinder axis & Orientation O2 | `theory/binder_simultaneity_2026-12-14.md:49,64` (`30e765c`); `theory/orientation_gap_2026-12-14.md:61-66` (`db3e0a1`) | **SILENT** on `A_EGT` (0 mentions; cylinder axis `S8` adds supplied ratio `E11`; oscillation axis fails as z-odd source `E3-E6`) | **EJECTED** (`E11`, `E3-E6`); **SUPPLIED** (`S8`, `S6`) |
| Return path & Large-body threshold | `theory/return_path_2026-12-14.md:89-94,111` (`e2bf3cb`); `theory/large_body_threshold_2026-12-14.md:30` (`b5f9533`) | **Explicitly leaves `A_EGT` slot SUPPLIED** (`return_path:94,111`); upgrades half-step to **DERIVED** transfer centre, far-field `5/12 * r^-2`; exact finite sphere **EJECTED** (`E3`) | **DERIVED** (transfer centre, `5/12 * r^-2`); **SUPPLIED** (`A_EGT` slot); **EJECTED** (finite sphere) |
| Polarity-ring 4096-cell cylinder | local `rederive_2026-12-10/sphere_integration/sphere_integration_rederived_2026-12-10.md:52-56,71-75` | Produces integer **128-cell lens** on `Z_64 x [64 bands]` (radius 32, 64 bands) with **SUPPLIED** polarity `P` & `n = 64`; **EJECTS** `128 * Hc` as a count because ring-step-to-band conversion `Hc` has no count form | **SUPPLIED** (4096 cylinder & 128 lens); **EJECTED** (`128 * Hc` as count) |
| Forcing a Euclidean sphere | `sphere_integration_rederived_2026-12-10.md:56,75`; `theory/aegt_*_recalculation_2026-12-09.md:9,34,47` | Closes the 128-cell lens to `128 * Hc` ONLY by **SUPPLYING** `Hc`, Euclidean sphere embedding, and `n = 64` (or `1024` pairings + `Hc / 8`). Does **NOT** yield the canon value `400 + 23/10` without an extra **SUPPLIED** / fitted offset | **SUPPLIED** (`128 * Hc` closure); **EJECTED** (as count-only derivation) |

**Comparison verdict:** Open Two Rocks geometries (triangular stack, independent-axis cylinder/box, cylinder + oscillation, binder/orientation cylinder-axis tests, return paths) are **SILENT** on `A_EGT` — they neither derive `A_EGT` nor carry an open flat-universe fractional parameter. The sole cylinder record touching `A_EGT` (`sphere_integration_rederived_2026-12-10.md`) yields the exact integer `128` (conditional on supplied `P` and `n = 64`), and forcing a Euclidean sphere multiplies `128` by the supplied continuous constant `Hc` to land on `128 * Hc`, not on `400 + 23/10`.

---

## 5. Recorded Conflicts Across Framings

1. **Meaning of X (4 conflicting readings, all SUPPLIED/ASSERTED):**
   - `2026-10-06` (`claude-memory:provenance_aegt_*_origin.md:84`, `canon_egt_two_postulates.md:69`): X marks the unknown exact decimal digits behind the rounded canon value.
   - `2026-12-09` (`theory/aegt_*_recalculation_2026-12-09.md:9,48,138`, conflict `RC-2`): X marked the slice reading, while `128 * Hc` is the two-sphere overlap and the canon value was a flat-frame fitting artifact.
   - `2026-12-17` (`tempo/2026-12-17.jsonl:33`): X marks the collision point of spheres (bubbles) across scales, while flat-plane papers inherit an open axis.
   - `2026-12-27` (`tempo/2026-12-27.jsonl:29`, today's prompt): the open fractional part is a flat-universe variable shared with an open spacing form.
2. **Value conflict:** `400 + 23/10` (canon) vs `400 + 2163/1000` (simulation ratio) vs `400 + 22/10` (amplitude column) vs `128 * Hc` (Euclidean two-sphere) remain unreconciled (**EMPIRICAL INPUT**).

---

## 6. Pre-Seal Prediction Scores

| Prediction | Sealed claim | Observed outcome | Score |
|---|---|---|---|
| P1 | Fixed values outnumber literal open-decimal hits; most X tokens are multipliers | Verified: fixed values (hundreds) vs literal open-decimal (2 in EGT-OS, 33 in claude-memory); 32 multiplier hits in EGT-OS | **HIT** |
| P2 | Canon value traces to rounding/fit; `128 * Hc` traces to supplied Euclidean geometry | Verified: `v56_boot_protocol.md` (`c4db58c`) + `b94b9f2` locked rounded canon; `128 * Hc` needs supplied `Hc` | **HIT** |
| P3 | Zero prior repo records of open spacing variable; `r_opt = 5/2` derived from P4 kernel | Verified: 0 prior physics hits for open spacing; `r_opt = 5/2` derived in `a_egt_derivation_attempt_2026-12-27.md:29` (caveat: `provenance_aegt_*_origin.md:84` has one prose remark grouping the canon tenth digit with the integer `3` in `exp(-r/3)`) | **HIT (with prose caveat)** |
| P4 | Open Two Rocks geometries are silent on `A_EGT`; only `sphere_integration_rederived` links 128-cell lens to `128 * Hc` and ejects it | Verified across all 16 rows of `cylinder_inventory.csv` | **HIT** |
| P5 | Forcing a sphere supplies `Hc` to yield `128 * Hc`, not the canon value, and conflicts with prior framings | Verified: `128 * Hc` misses canon by `176140340506/10^12`; 4 conflicting framings documented | **HIT** |
| P6 | Clean record achieves 0 hygiene hits and 0 forbidden substrings | Verified by `hygiene_scan.py` and strict regex check | **HIT** |

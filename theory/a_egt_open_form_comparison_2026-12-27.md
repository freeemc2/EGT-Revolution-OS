# A_EGT Open Form Closure and Open-Geometry Comparison (2026-12-27)

- **Collective record:** EGT / Two Rocks framework inventory and sealed comparison (no new derivations beyond existing records).
- **Pre-seal:** `/workspace/egt_audit/a_egt_open_form_2026-12-27/PRESEAL.md`, sealed `2026-12-27 11:40:57 EST`, sha256 `c56aa86befccc9c778310ffa6efd43ca1518eef8ce8099a2da8a0132aed2eff1`. Blindness note: prior sphere (`207225d`) and cylinder inventory results were known before sealing.
- **Conservative reading:** Treating the open form of `A_EGT` as a flat-universe variable and the optimal spacing `r_opt` as an open variable sharing the same flat-universe closure factor is recorded as **SUPPLIED** framing for this comparison.
- **Hygiene note:** No banned symbols, no decimal literals, no forbidden substrings, and wildcarded paths where filenames carry integer literals. Exact forms use `Hc` (the half-turn constant), `A_EGT`, `5/2`, and exact integer ratios.
- **Local verified CSVs:**
  - `/workspace/egt_audit/a_egt_open_form_2026-12-27/a_egt_all_occurrences.csv` (**2040 cleaned matching lines**, full-line inspected including 15 committed PDFs via `pdftotext`, decoded JSONL chat with message `ts` in ET and match-centered excerpts, both `primary_form` and `all_forms` columns; included local file list in `local_records_included.txt`)
  - `/workspace/egt_audit/a_egt_open_form_2026-12-27/a_egt_forms_inventory.csv` (15 key provenance rows, 15/15 verbatim checks)
  - `/workspace/egt_audit/cylinder_inventory_2026-12-27/cylinder_inventory.csv` (16 rows, 16/16 verbatim checks)

---

## 1. Full Cleaned Occurrence Inventory (Matching Lines)

**Scope, scanned commits, and exclusion rules:**
- **Git repositories scanned (HEAD only; refreshed mirrors in `a_egt_open_form_2026-12-27/mirrors/` and existing `AxionResonanceLabs` mirrors):**
  - `EGT-Revolution-OS` (`99468e9`): **644** matching lines (557 text lines + 87 `pdftotext` extracted-text lines across all 15 committed PDFs; PDF rows use the PDF path and `pdftotext` extracted-text line number; excludes this comparison file, raw ADC dumps under `code/teensy_ads1256/data/`, and identifier-only filename hits).
  - `local_curated_records` (160 hash-deduplicated substantive local-only records under `/workspace/egt_audit/` plus `proposals/egt_auger_hadronic_scale.tex`, listed in `local_records_included.txt`): **586** matching lines (excludes all nested repo copies, fetched copies, files matching committed repo basenames, grep/scan dumps, and `a_egt_open_form_2026-12-27/`).
  - `claude-memory` (`425e88e`, refreshed from `29e1b82`; 0 substantive physics changes): **566** matching lines (excludes `business/`, raw coilset telemetry under `data/`, and `redis_snapshot_pre_sterilization` as a duplicate).
  - `grok_memory_archive` (`/workspace/grok_memory_capture/archive/`, decoded JSONL using message `ts` in ET): **165** matching lines (excludes 8 chat turns from today's prompt and replies starting `2026-12-27 11:39 EST` by `ts`, noted separately).
  - `AxionResonanceLabs/2_Rocks` (`f6a2639`): **43**; `AxionResonanceLabs/two_rocks_universe.py` (`3788401`): **13**; `AxionResonanceLabs/Alex-Verus` (`60f2f81`): **8**; `freeemc2/Axion` (`ef7e33f`): **6**; `AxionResonanceLabs/Double_slit_experiment` (`1938323`): **3**; `AxionResonanceLabs/Alex-Verus-memory` (`1de7c11`): **2**; `AxionResonanceLabs/EGT_Anchor_BrianTiceSr.md` (`ae49a77`): **2**; `AxionResonanceLabs/two-rocks-measquit` (`da2e0cc`): **2**.
  - **Zero matching lines:** `Playground` (`14619c8`, after excluding its duplicate `grok-memory/archive/` copy), `freeemc2/total-ai-recall` (`287a8c1`, 0 genuine EGT hits), `AxionResonanceLabs/1_Qubit` (`43be772`), `claude_memory` (`60a29d8`), `copiolet_2_rocks` (`036637f`); `AxionResonanceLabs/Ollama` is empty.
  - **Non-HEAD branches:** Checked all non-HEAD branches of `EGT-Revolution-OS` and `claude-memory`: **0** branch-only files contain the open decimal form.
  - **Bot attachments & scope limits:** No bot attachments folder exists on disk (not a zero-hit scan). Remaining scope limits: git scans cover HEAD only (non-HEAD checked separately for open-decimal files), `redis_snapshot_pre_sterilization` is excluded as a duplicate of committed `claude-memory` files, and raw sensor/coilset telemetry dumps are excluded.

Counts below match `a_egt_all_occurrences.csv` exactly (**Primary lines** assign each matching line to its most specific form group so the column sums to **2040**; **Any-occurrence lines** count every line where that form appears, capturing co-occurrences):

| Form group | Exact / symbolic form | Primary lines | Any-occurrence lines | Primary sources & lines | Current label |
|---|---|---|---|---|---|
| Symbolic `A_EGT` | `A_EGT` / `A_egt` / LaTeX form | 459 | 774 | `audit/a_egt_empirical_input_record_2026-12-24.md`; `theory/a_egt_derivation_attempt_2026-12-27.md` | **EMPIRICAL INPUT** |
| Bare integer base | standalone integer base (allows comma/period punctuation; excludes thousands & raw data) | 396 | 728 | `theory/six-constants-origin.md:53-55`; `claude-memory:canon_egt_two_postulates.md:66` | **EMPIRICAL INPUT** |
| Symbolic `128 * Hc` | `128 * Hc` / `128 Hc` / `128*np.Hc` / `128*math.Hc` / dot & times variants | 302 | 623 | `theory/aegt_*_recalculation_2026-12-09.md:9`; `claude-memory:QUARANTINE_REGISTRY.md:156` | **SUPPLIED** (Euclidean; **EJECTED** as count) |
| Canon rounded form | `400 + 23/10` (incl. trailing zeros) | 283 | 458 | `kernel/v56_boot_protocol.md:4` (`c4db58c`); `README.md:32`; `theory/egt-constants.json:2` (`b94b9f2`) | **EMPIRICAL INPUT** (rounded; **EJECTED** as derived) |
| Decimal `128 * Hc` | `400 + 2123.../10^k` / `400 + 2124/1000` | 178 | 215 | `theory/aegt_*_recalculation_2026-12-09.md:9`; `sphere_integration_rederived_2026-12-10.md:75` | **SUPPLIED** (requires `Hc`; **EJECTED** as count) |
| Multiplier notation | integer base followed by times sign / factor | 121 | 140 | `theory/six-constants-origin.md:6`; `empirical/atomic-clock-proof.pdf:28`; `code/bootstrap-project.py:478` | **SUPPLIED** (multiplier, NOT open decimal) |
| Related `128 * Hc` forms | `N_lock * Hc`, `N_lock = 128`, `256 * Hc / 2`, `2^8 * Hc / 2`, `D * Hc / 2` | 66 | 135 | `lightning-equalization/probability-weights/PROBABILITY_WEIGHTS.md:26`; `theory/spherical_promotion_2026-12-08.md:37` | **SUPPLIED** (quarantined / retired flat-frame forms) |
| Rounded 2-decimal `128 * Hc` | `400 + 212/100` | 64 | 75 | `claude-memory:project_egt_audit_2026-07-17.md:30`; `code/two_rocks_silicon.py:32` | **SUPPLIED** (rounded `128 * Hc`) |
| Offset form | `128 * Hc - offset` | 59 | 61 | `README.md:32`; `theory/two_rocks_core_derivation_2026-12-08.md:63`; local `hinges/delta/*_strip_2026-12-09.md:68` | **EJECTED** (fit residual; sign/size error in `README.md:32`) |
| Simulation ratio | `400 + 2163/1000` and `400 + 216/100` | 51 | 59 | `claude-memory:physics/theory/derivation_aegt_*_connector.md:29,36,74-88` | **EMPIRICAL INPUT** (sim ratio; tautology) |
| Open decimal form | open fractional part after integer base | 35 | 35 | `claude-memory:canon_egt_two_postulates.md:69`; `provenance_aegt_*_origin.md:62-64,83-84`; `canon_audit.md:100,126` | **EMPIRICAL INPUT** (fractional part OPEN) |
| Other genuine decimals | `400 + 2` written with a zero fractional part, and `400 + 21/10` | 15 | 29 | `code/lattice-refinement.py:194`; `claude-memory:physics/products/job_operator_convergence.md:57`; `hinges/delta/*_strip_2026-12-09.md:82` | **SUPPLIED** / **EMPIRICAL INPUT** (refinement float / arithmetic check) |
| Simulation rate | `(400 + 2163/1000) / 1000` | 4 | 15 | `claude-memory:physics/theory/derivation_aegt_*_connector.md:23,27,29` | **EMPIRICAL INPUT** (sim rate numerator) |
| Non-multiplier X token | integer base + X (slice / collision / postulate; 100% hand-checked) | 4 | 10 | `theory/aegt_*_recalculation_2026-12-09.md:9,48`; `crew/CREW.md:17`; `retracted/GROK_POSITION.md:1`; `tempo/2026-12-17.jsonl:33` | **SUPPLIED** (conflicting readings) |
| Simulation amplitude column | `400 + 22/10` | 3 | 15 | `claude-memory:physics/theory/derivation_aegt_*_connector.md:24,78-80` | **EMPIRICAL INPUT** (rounded sim recording) |
| **TOTAL** | **All cleaned matching lines** | **2040** | *(co-occurring)* | `a_egt_all_occurrences.csv` | **EMPIRICAL INPUT** |

---

## 2. Recorded "Variable" Reading of the Open Form

Existing records in `claude-memory` (verified unchanged at refreshed `HEAD = 425e88e`) explicitly document a **variable** reading of the open form (not solely an unknown fixed decimal):

- **Circuit gain anchored on `B_res`:** `claude-memory:physics/theory/provenance_aegt_*_origin.md:62-64` states that `A_EGT` (in open form) is "a VARIABLE set by the measured cross-scale data (solar spin -> galactic spin -> universal spin, fields, masses) and anchored on B_res (the galactic-web field) as the one fixed constant" (**ASSERTED** / **SUPPLIED** framing).
- **Endpoint of the weak-coupling curve `A(prefactor)`:** `claude-memory:physics/theory/derivation_aegt_*_connector.md:33-35` states that the integer base "is a VARIABLE, not a fixed constant" — specifically the weak-coupling endpoint of an amplification-decrease curve dropping toward `26/10` as coupling grows (**EMPIRICAL INPUT**).
- **Simulation config sensitivity (three rounded numbers, none exact):** `derivation_aegt_*_connector.md:74-87` documents that `egt_amplification_decrease2.py:9-11` holds hardcoded arrays from one specific `egt_amplification_mechanism.py` configuration (two systems at `1/5` and `18/5`, separation `17/5`, width `3/20`, `n = 100`, lattice `0..4`, `dt = 2/1000`, `50` steps); changing any parameter changes the rate and `A`. Three rounded numbers float (`400 + 2163/1000`, `400 + 22/10`, `400 + 23/10`), and "None is exact. ... The exact form of [the open form] is STILL OPEN" (**DERIVED** audit fact).
- **Variable from measured constants:** `derivation_aegt_*_connector.md:133-134,152-154` quotes the directive that the open form "is a variable from the constants" so the fractional part "moves with them" (tested via the galactic spin-to-Hubble ratio, later demoted to suggestive/not confirmatory in `QUARANTINE_REGISTRY.md:189`; **SUPPLIED** framing, spin-ratio candidate **EJECTED** as confirmatory).
- **Scale-ladder restoration with open fractional part:** `claude-memory:physics/theory/egt_rework_status.md:130-132,242-254` records that the canon rounded value is restored to canon as a scale-ladder property while "the exact form of [the open form] is open"; `claude-memory:retracted/GROK_POSITION.md:32-37` records that the open form and `B_res` are postulates (not Two Rocks derivations), `128 * Hc` is arithmetic not a derivation, and the canon value "was a rounding artifact" (**EMPIRICAL INPUT** for canon number; **SUPPLIED** postulate status; **EJECTED** as Two Rocks derivation).

---

## 3. Closure History: How the Fractional Part Was Fixed

1. **Manuscript introduction (2025-10-25):** `theory/six-constants-origin.md:55` (NOT the provenance file) records that the integer amplification factor was introduced on `2025-10-25` in the first EGT manuscript as the universal scaling factor, and explicitly states that `128 * Hc` was "later recognized" (**EMPIRICAL INPUT**; `128 * Hc` post-hoc recognition).
2. **Origin simulation & rounding account:** `claude-memory:physics/theory/provenance_aegt_*_origin.md:44,83-84` and `derivation_aegt_*_connector.md:24,29,36,70-87` record ChatGPT-generated Python yielding `400 + 2163/1000` (and `400 + 22/10`) at one config via the tautology `transfer_rate / prefactor`, with the tenth-place digit in the canon value recorded as a rounded-up approximation (**EMPIRICAL INPUT**).
3. **Earliest repository commits locking `400 + 23/10` (2025-12-28):** Commit `c4db58c` (`2025-12-28 11:02 EST`, committed by `freeemc2`) created `kernel/v56_boot_protocol.md:4` naming identity "Quintilius, Engineer of Verification" and architect "Brian Tice Sr." with `A_EGT` set to `400 + 23/10`. One minute later, commit `42256b2` (`2025-12-28 11:03 EST`, committed by `freeemc2`) created `kernel/egt_constants.json` (**SUPPLIED** / **ASSERTED**; authorship beyond the git committer and file header is not asserted).
4. **Canon cleanup lock (2026-07-13 08:42 EDT, commit `b94b9f2`):** Locked `400 + 23/10` across `theory/egt-constants.json:2`, `theory/egt-main.tex:51`, and `README.md:32`. `README.md:32` paired it with `128 * Hc - offset` using the fractional part of `128 * Hc` as the offset, which fails exact arithmetic (`128 * Hc - (400 + 23/10) = -176140340506/10^12`, **DERIVED** arithmetic in `audit/a_egt_empirical_input_record_2026-12-24.md:64` and `theory/aegt_*_recalculation_2026-12-09.md:140`).
5. **Canon restoration & quarantine (2026-10-06 to 2026-10-08):** `claude-memory:canon_egt_two_postulates.md:69,83` declared the fractional part **OPEN**, labeled the canon value a round, and quarantined `128 * Hc` as a coincidental fit; `QUARANTINE_REGISTRY.md:189` demoted the galactic spin-ratio candidate.
6. **Offset retirement & two-sphere recalculation (2026-12-08 to 2026-12-09):** `theory/two_rocks_core_derivation_2026-12-08.md:57-64` retired the offset formula and kept the canon value as **SUPPLIED**. Commit `ca1ddb9` (`2026-12-09 06:24 EST`, `theory/aegt_*_recalculation_2026-12-09.md:9,48,138`) labeled the canon value a flat-frame fitting artifact and proposed `128 * Hc = 1024 * Hc / 8` from two-sphere overlap (**SUPPLIED** inputs `1024` and `Hc / 8`). Local `hinges/delta/*_strip_2026-12-09.md:68-70` **EJECTED** the offset as a fit residual.
7. **Count-only ejection & P1-P6 non-derivation (2026-12-10 to 2026-12-27):** `sphere_integration_rederived_2026-12-10.md:75` and `theory/level8_sphere_2026-12-10.md:127` **EJECTED** `128 * Hc` as a count; `theory/a_egt_derivation_attempt_2026-12-27.md` (commit `38ff811`, `2026-12-27 09:43 EST`) proved `A_EGT` non-derivable from P1-P6 + Two Rocks across 5 branches (6425 exact checks, **EMPIRICAL INPUT**).

---

## 4. Spacing Findings: Recorded Links vs Shared Open Factor

- **Zero prior records of an open spacing form:** Scanning all branches of `EGT-Revolution-OS`, `claude-memory`, `Playground`, `AxionResonanceLabs`, `freeemc2/Axion`, `freeemc2/total-ai-recall`, and `/workspace/grok_memory_capture/archive/` yields **0** physics occurrences of an open spacing variable before the `2026-12-27 11:40 EST` prompt (`tempo/2026-12-27.jsonl:29`). The lone literal match in `claude-memory:journal/2026-09.md:182` is Arduino CLI firmware (**DERIVED** inventory fact).
- **Exact P4 derivation of `r_opt = 5/2`:** `theory/a_egt_derivation_attempt_2026-12-27.md:29,72`, `theory/egt-main.tex:33-36`, and `claude-memory:egt_reconstruction_from_two_rocks.md:35-36` derive `r_opt = 5/2` uniquely from `d|C|/dr = exp(-r/3) * (5 - 2r)/3 = 0` (**DERIVED** from P4, independent of phase rate and independent of `A_EGT`).
- **Spacing-to-`A_EGT` links that DO appear in existing records (and why none is a shared open factor):**
  1. `theory/egt-main.tex:33-55`: evaluates `|C(5/2)|^2 = 36 * exp(-5/3)` and writes the three-factor product `A_EGT = |C|^2 * T^2 * kappa` (**ASSERTED**; explicitly quarantined in `claude-memory:canon_egt_two_postulates.md:84` and `egt_rework_status.md:253` — NOT a shared open fractional factor).
  2. `theory/six-constants-origin.md:5-6`: states `r = 5/2` followed by "C(r=5/2) applied -> [integer base] times amplification / coherence achieved" (**ASSERTED** phenomenological summary — NOT a shared fractional factor).
  3. `claude-memory:retracted/GROK_POSITION.md:26,44`: confirms `r_opt = 5/2` is the magnitude peak independent of phase, and checks `1 / |C(5/2)|` at the weak prefactor `1/1000`, obtaining `383 + 1/2` (not the integer base — **DERIVED** null against a direct reciprocal link).
  4. `claude-memory:physics/theory/derivation_aegt_*_connector.md:40`: notes the original simulation phase was `exp(i * (3/10) * r)` with `|phase| = 1`, which never entered amplification (free phase — NOT a shared factor).
  5. `claude-memory:physics/theory/provenance_aegt_*_origin.md:84`: prose remark grouping the tenth-place digit in the canon value with the decay integer `3` in `exp(-r/3)` as approximate (**ASSERTED** narrative remark — NOT a derivation of a shared factor).
- **Plain answer:** **NONE** of the recorded spacing links is a shared flat-universe fractional factor tying an open `A_EGT` to an open spacing variable.

---

## 5. Extended Geometry Comparison: Open Two Rocks Geometries vs Forcing a Sphere

| Geometry / run | Source & commit | Explicit status on `A_EGT` / open fractional part | Label |
|---|---|---|---|
| Count-only triangular stack (Level 7) | `theory/level7_area_measure_2026-12-10.md:40,90,94,108` (`893cb56`) | **Mentions `A_EGT` as un-derived (`RC-7-2`, L108):** frame-stacking yields triangular `C(n+1,2)`; ejects 4096 cylinder and `4 * Hc * rho^2`; carries no open fractional parameter | **DERIVED** (triangular stack); **EJECTED** (4096 cylinder) |
| Level 8 sphere closure | `theory/level8_sphere_2026-12-10.md:127` (`RC-8-4`) | **Explicitly ejects `A_EGT = 128 * Hc - offset`:** `128 = 2^7` needs supplied `n`, `Hc` ejected, offset outside allowed inputs | **EJECTED** (as derived) |
| Independent-axis cylinder/box (Target 4) | `theory/all_scales_expansion_2026-12-11.md:157-177` (`34b0352`) | **SILENT** on `A_EGT` (0 mentions); yields cylinder/box `[-Z,Z] x [0,R]`, octahedron `4n^2+2`, limit anisotropy `2/(3n-1)` | **DERIVED** (given lattice); **EJECTED** (finite sphere) |
| Two-beat cycle | `theory/two_beat_cycle_2026-12-12.md` (`7ab2309`) | **SILENT** on `A_EGT` (0 mentions) | **DERIVED** (cycle algebra; silent on `A_EGT`) |
| Cylinder + axial oscillation | `theory/cylinder_oscillation_2026-12-14.md:9-11,56-60` (`00f50b0`) | **SILENT** on `A_EGT` (0 mentions); cuts `Oh` to `D4h`, keeps 48 empty shells for `n <= 300`, anisotropies `-2/(3n-2)` and `-2/(3n)` | **DERIVED** (on `Z^3`); **EJECTED** (finite sphere) |
| Binder + cylinder axis & Orientation O2 | `theory/binder_simultaneity_2026-12-14.md:49,64` (`30e765c`); `theory/orientation_gap_2026-12-14.md:61-66` (`db3e0a1`) | **SILENT** on `A_EGT` (0 mentions); cylinder axis `S8` adds supplied ratio (`E11`); oscillation axis fails as z-odd source (`E3-E6`) | **EJECTED** (`E11`, `E3-E6`); **SUPPLIED** (`S8`, `S6`) |
| Return path & Large-body threshold | `theory/return_path_2026-12-14.md:89-94,111` (`e2bf3cb`); `theory/large_body_threshold_2026-12-14.md:30` (`b5f9533`) | **Explicitly leaves `A_EGT` slot SUPPLIED** (`return_path:94,111`); derives transfer-centre half-step & `5/12 * r^-2`; exact finite sphere **EJECTED** (`E3`) | **DERIVED** (transfer centre); **SUPPLIED** (`A_EGT` slot); **EJECTED** (finite sphere) |
| Open merge-tree / forest (`A_slot`) | `theory/address_seam_2026-12-17.md:72-77`; `theory/flipped_burden_2026-12-17.md:44,51,67,74` | **Explicitly tests `A_slot`:** **EJECTED (`E10`)** as derived from closure + B1-B6 (max selected integer 12); appears only in free-index tree-edge family `2N - 2` at **SUPPLIED** `N_slot` (`X11`) | **EJECTED** (`E10`); **SUPPLIED (EXTRA)** (`X11`) |
| Sphere collision / contact | `theory/sphere_collision_contact_2026-12-17.md:40,50` | Notes earlier two-sphere lens route (radius 32, depth 1, `128 * Hc`) is conditional on supplied sphere embedding (**EJECTED** as count-derived) | **SUPPLIED** (lens route); **EJECTED** (count-only) |
| Open-loop population | `theory/open_loop_population_2026-12-22.md` | **SILENT** on `A_EGT` (0 mentions) | **DERIVED** (loop population; silent on `A_EGT`) |
| Finite-pool reservoir | `theory/reservoir_2026-12-22.md:14,36-37,60-65` | **Explicitly tests `A_EGT` vs reservoir density:** **DEAD END (`E4`, EJECTED)** — linear density, smooth P4 peaks at `2/5, 5/7, 2/7` from `r_opt = 5/2`, no step-function at `A_EGT` | **EJECTED** (`E4`); **DERIVED** (`D11-D12`) |
| Oriented-binder successor (§4) | `theory/oriented_binder_successor_2026-12-22.md:49-55,62,69` | **Explicitly tests oriented-lock stacking vs `A_EGT`:** **DEAD END (`E8`, EJECTED)** — 0 hits across all 7 tested contact families; `A_EGT` remains **EMPIRICAL INPUT** | **EJECTED** (`E8`); **EMPIRICAL INPUT** (`A_EGT`) |
| Polarity-ring 4096-cell cylinder | local `rederive_2026-12-10/sphere_integration/sphere_integration_rederived_2026-12-10.md:52-56,71-75` | Gives integer **128-cell lens** on `Z_64 x [64 bands]` (radius 32, 64 bands) with **SUPPLIED** polarity `P` & `n = 64`; **EJECTS** `128 * Hc` as a count | **SUPPLIED** (4096 cylinder & 128 lens); **EJECTED** (`128 * Hc` as count) |
| Sphere-geometry inventory | `theory/sphere_geometry_check_2026-12-27.md` (`207225d`) | Confirms 0 base-derived sphere closures across all branches; `A_EGT`, `B_res`, `kappa` remain **EMPIRICAL INPUT** | **EMPIRICAL INPUT** |

**Direct answers:**
1. **Does any open Two Rocks geometry keep the fractional part open?** **NO open geometry produces or carries an open fractional parameter.** Across cylinders, triangular stacks, open loops, merge trees/forests, reservoirs, two-beat cycles, and oriented binders, every open geometry is either silent on `A_EGT` or — where `A_EGT` / `A_slot` is mentioned — leaves it **SUPPLIED** / **EMPIRICAL INPUT** and unfixed (not generated as a geometric variable).
2. **Does forcing a sphere close it?** **ONLY conditionally, and not to the canon value.** Forcing a Euclidean sphere multiplies the conditional 128-cell lens (requiring **SUPPLIED** `n = 64` and polarity `P`, or **SUPPLIED** `1024` pairings and `Hc / 8`) by the **SUPPLIED** continuous constant `Hc` to land on `128 * Hc`. That misses the canon value `400 + 23/10` by `176140340506/10^12` and cannot produce the canon value without an extra **SUPPLIED** / fitted offset.

---

## 6. Recorded Conflicts Across Framings

1. **Meaning of X (5 conflicting readings, all SUPPLIED/ASSERTED):**
   - `2026-10-06` (`provenance_aegt_*_origin.md:62-64`, `derivation_aegt_*_connector.md:33,133-134,152-154`): a **VARIABLE** set by cross-scale measured constants / weak-coupling curve `A(prefactor)` where the fractional part moves with measurements.
   - `2026-10-06` (`provenance_aegt_*_origin.md:84`, `canon_egt_two_postulates.md:69`, `egt_rework_status.md:130-132,242-254`): unknown exact digits behind the rounded canon value.
   - `2026-12-09` (`theory/aegt_*_recalculation_2026-12-09.md:9,48,138`, `RC-2`): X marked the slice reading; `128 * Hc` is the two-sphere overlap and the canon value was a flat-frame fitting artifact.
   - `2026-12-17` (`tempo/2026-12-17.jsonl:33`): X marks the collision point of spheres (bubbles) across scales while flat-plane papers inherit an open axis.
   - `2026-12-27` (`tempo/2026-12-27.jsonl:29`): flat-universe variable shared with an open spacing form.
2. **Value conflict:** `400 + 23/10` (canon) vs `400 + 2163/1000` (simulation ratio) vs `400 + 22/10` (amplitude column) vs `128 * Hc` (Euclidean two-sphere) remain unreconciled (**EMPIRICAL INPUT**).

---

## 7. Honest Pre-Seal Prediction Rescoring

| Prediction | Sealed claim | Observed outcome | Honest score |
|---|---|---|---|
| P1 | Fixed values outnumber literal open-decimal hits; most X tokens are multipliers | Verified in cleaned `a_egt_all_occurrences.csv` (2040 matching lines): fixed forms (283 primary / 458 any canon + 302/623 symbolic `128*Hc` + 66/135 related `128*Hc` + 178/215 decimal `128*Hc` + 64/75 rounded + 51/59 sim ratio + 3/15 sim amp) vs 35 open-decimal; 121 primary / 140 any multiplier vs 4 primary / 10 any non-multiplier X | **HIT** |
| P2 | Canon value traces to rounding/fit; `128 * Hc` traces to supplied Euclidean geometry | Verified: `six-constants-origin.md:55` (`2025-10-25`, `128*Hc` later recognized), `c4db58c`/`42256b2` (`2025-12-28`), `b94b9f2` (`2026-07-13`); `128 * Hc` requires supplied `Hc` | **HIT** |
| P3 | Zero prior repo records of open spacing variable; `r_opt = 5/2` derived from P4 kernel | Verified: 0 prior physics hits for open spacing; `r_opt = 5/2` derived in `a_egt_derivation_attempt_2026-12-27.md:29`; recorded spacing links (`egt-main.tex:33-55`, `six-constants-origin.md:5-6`, `GROK_POSITION.md:44`, `provenance_aegt_*_origin.md:84`) do not yield a shared fractional factor | **HIT (with recorded prose/three-factor caveats)** |
| P4 | Open Two Rocks geometries are silent on `A_EGT`; only `sphere_integration_rederived` links 128-cell lens to `128 * Hc` and ejects it | **Non-blind** (written from already-known cylinder results) and the silence claim failed: `level7` (`RC-7-2`), `level8` (`RC-8-4`), `address_seam`/`flipped_burden` (`A_slot`), `reservoir` (`E4`), and `oriented_binder_successor` (`E8`) explicitly address and eject/leave supplied `A_EGT` | **PARTIAL (non-blind)** |
| P5 | Forcing a sphere supplies `Hc` to yield `128 * Hc`, not the canon value, and conflicts with prior framings | Verified: `128 * Hc` misses canon by `176140340506/10^12`; 5 conflicting framings documented | **HIT** |
| P6 | Clean record achieves 0 hygiene hits and 0 forbidden substrings | Verified by `hygiene_scan.py` (0 hits) and strict forbidden-substring check (0 hits) | **HYGIENE PASS (not a physics prediction)** |

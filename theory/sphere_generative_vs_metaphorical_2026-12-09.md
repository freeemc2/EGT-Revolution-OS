# Sphere as generative rule versus sphere as picture: survey of sphere, bubble and shell usage (2026-12-09)

Scope: one labeled survey file. Nothing else in either repo is edited by this file. Sources: freeemc2/EGT-Revolution-OS at ca1ddb9 (read-only) and freeemc2/claude-memory at 0753184 (reference only).

Labels: [supplied] given as input, not derived here. [asserted] stated without a proof. [derived] follows from the inputs by stated math. [open] unresolved. Rules sealed before any file was read: SHA-256 ac3d21ab0c5cbcd8f4c374c6727b6d865909151e3efedd523a01d3476817de7e, 06:25:27 EST, 2026-12-09 (box path /workspace/egt_audit/sphere_survey/SEALED_RULES.md). No time quantity, no c and no velocity dimension appear in any expression below; ordering is count ordering.

## 1. Supplied text (t89u item 5, verbatim)

"SPHERE-AS-GENERATIVE-RULE: Bubble theory in cosmology draws spheres as pictures of separate universes. The EGT claim is the sphere as the rule underneath — producing counting, integers, transfer. Document the distinction between metaphorical sphere usage and generative sphere usage across the repo."

## 2. Classification rules (sealed)

- GENERATIVE: the sphere or shell is used as the operator that produces a count, integer or transfer, with the math shown in the file (examples: 64 steps per closure; cos-difference weights summing to 4π; 1024 = 32×32; shell occupancy).
- METAPHORICAL: sphere, bubble or shell used as a picture or analogy, with no count produced.
- CLAIMED-GENERATIVE-UNSHOWN: generative language, but no derivation in the file.
- OTHER (outside the three class counts): phase-law label "spherical" with no sphere object, file-name or path tokens, substrings (ionosphere, atmosphere, PowerShell), unrelated uses.
- Reduction for each GENERATIVE hit: REDUCES (follows from E(A,B) = (A∪B, ∅) by counting distinctions, with no supplied constant), SUPPLIED (uses at least one supplied input: Δφ = π/32, 32 steps per half-cycle, 64 per closure, R = 32, Euclidean 4πρ², π, cos), ASSERTED (no path shown).

## 3. Counts per class (EGT-Revolution-OS)

Scan pattern spher|bubble|shell, case-insensitive, all tracked text files. 37 files, 485 hit lines.

| Class | Lines | Files with at least one line of the class |
|---|---|---|
| GENERATIVE | 89 | 12 |
| CLAIMED-GENERATIVE-UNSHOWN | 32 | 8 |
| METAPHORICAL | 111 | 18 |
| OTHER | 253 | 27 |
| Total | 485 | 37 |

OTHER splits (253 lines): CMake build log (PowerShell paths) 124; "spherical" as a phase-law or rebuild label 81; foundational-test rule wording ("sphere cannot run without it") 12; file-name, path and seal tokens 12; ionosphere/atmosphere substrings and heliosphere in a reference title 7; cr_mesh scripts (content not read, 4 lines by line number: cr_billion_reform.py 38, 67; cr_supervisor.py 125; setup_supervisor_task.ps1 13); hinge, shell-index definition and unrelated uses 13 (124 + 81 + 12 + 12 + 7 + 4 + 13 = 253). Files can hold lines of more than one class, so the file column sums above 37.

## 4. Per-file table with line numbers (EGT-Revolution-OS)

| # | File | Lines | Class | Note |
|---|---|---|---|---|
| 1 | audit/no-time-rule-2026-12-09.md | 46,289 | OTHER | file-name token only |
| 2 | code/EGT_cosmology_check_FINDINGS.md | 50,53,66,76 | OTHER | 'spherical' = phase-law label, no sphere object |
| 3 | code/EGT_cosmology_check_FINDINGS.md | 154 | METAPHORICAL | standard gravitational radius of a sphere |
| 4 | code/EGT_cosmology_check_FINDINGS.md | 167 | OTHER | file-name token only |
| 5 | code/cosmic_em_gravity.py | 15,505,508,511,539–541,614–615,647,674 | METAPHORICAL | Hill-sphere / bubble overlap picture, no count produced by the sphere |
| 6 | code/cosmic_em_gravity.py | 138 | METAPHORICAL | power through Hubble sphere (formula), no count produced |
| 7 | code/cosmic_em_gravity.py | 684,701,770,773,784,805–806,808–809,816,827,931,935–936,944,946,948,1039,1048,1123,1202 | OTHER | 'spherical' = phase-law label |
| 8 | code/cosmic_em_gravity.py | 1194 | GENERATIVE | sphere area 4*pi*rho^2 = 128pi at rho = sqrt(32): math shown |
| 9 | code/cr_mesh/cr_billion_reform.py | 38,67 (content not read) | OTHER | cr_mesh script; content not read; line numbers only |
| 10 | code/cr_mesh/cr_supervisor.py | 125 (content not read) | OTHER | cr_mesh script; content not read; line numbers only |
| 11 | code/cr_mesh/setup_supervisor_task.ps1 | 13 (content not read) | OTHER | cr_mesh script; content not read; line numbers only |
| 12 | code/derive_gravity_from_Cr.py | 338,343,345,348,361,409–410,415 | METAPHORICAL | N points in a sphere: geometric container |
| 13 | code/derive_gravity_from_Cr.py | 480–481,483,486 | METAPHORICAL | bubble picture: 'What if gravity IS the bubble?' |
| 14 | code/derive_gravity_from_Cr.py | 553,584,611,614,619,631,644,651,655,705,709–710,718,720 | OTHER | 'spherical' = phase-law label |
| 15 | code/derive_rstar_standoff.py | 4,21,33,41,51 | METAPHORICAL | standoff shell at rho = 2.5: a locus, no count produced |
| 16 | code/derive_triadic_force.py | 36–37,60,78 | METAPHORICAL | restoring shell at rho = 2.5: a locus, no count produced |
| 17 | code/galactic_em_gravity.py | 9,95,489,492,495,523–524,531,581–582,619,625,642 | METAPHORICAL | Hill-sphere / bubble overlap picture |
| 18 | code/galactic_em_gravity.py | 652,708,711,720,724,739,743,807,811–812,820,822 | OTHER | 'spherical' = phase-law label |
| 19 | code/mass_decomposition.py | 75,89 | OTHER | 'spherical' = phase-law label |
| 20 | code/omega_and_G_check.py | 24 | METAPHORICAL | mass in a sphere: standard formula |
| 21 | code/pico_ad7606/build/CMakeFiles/CMakeConfigureLog.yaml | 124 lines (PowerShell path) | OTHER | build log; 'shell' = PowerShell path only; 124 raw lines |
| 22 | code/pioneer_probe_anomalies.py | 53 | OTHER | 'atmospheric' substring |
| 23 | code/poincare_Cr_no_surgery.py | 8,52 | METAPHORICAL | Ricci-flow surgery caps: standard topology |
| 24 | code/solar_em_gravity.py | 14,19,84,149–150,155–156,238,454,457,460,479,486,489,494–496,501,503,528–529,559 | METAPHORICAL | heliosphere / Hill sphere / bubble boundary picture |
| 25 | code/two_rocks_three_postulates.py | 125 | OTHER | 'bubbles' = pipeline hazard, unrelated |
| 26 | drafts-unpublished/millennium-problems-Cr-2026-08-08.md | 345 | METAPHORICAL | surgery hemisphere: standard topology |
| 27 | drafts-unpublished/universe-circuit-2026-08-08.md | 63 | METAPHORICAL | spherically symmetric field: standard |
| 28 | drafts-unpublished/universe-circuit-2026-08-08.md | 400 | OTHER | heliosphere in a reference title |
| 29 | lightning-equalization/EGT_COMPLETIONS_ADDENDUM.md | 46 | METAPHORICAL | round sphere as Hamilton limit: standard |
| 30 | lightning-equalization/hypothesis/HYPOTHESIS_PAPER.md | 15 | OTHER | 'ionosphere' substring only |
| 31 | lightning-equalization/jupiter/JUPITER_PAPER.md | 9,17,58,65 | OTHER | 'ionosphere/atmosphere' substring only |
| 32 | lightning-equalization/kilogram-loop.md | 7,50,62–63 | OTHER | 'spherical' = phase-law label / rebuild label |
| 33 | lightning-equalization/kilogram-loop.md | 39 | CLAIMED-GENERATIVE-UNSHOWN | 'lens fraction read at a specific shell depth' [asserted] in file; no derivation |
| 34 | protocol/no_time_rule_2026-12-09.md | 41,329 | OTHER | file-name token only |
| 35 | theory/aegt_402_recalculation_2026-12-09.md | 1,9,24 | CLAIMED-GENERATIVE-UNSHOWN | two-sphere overlap origin of 128pi: supplied, count test not reduced |
| 36 | theory/aegt_402_recalculation_2026-12-09.md | 11,26,42,45–46,48,59,64,141,147,149,177 | METAPHORICAL | slice-versus-sphere discussion, equivalent forms, no count produced by a sphere |
| 37 | theory/aegt_402_recalculation_2026-12-09.md | 28,30–31,34,57,182–183,187 | GENERATIVE | count test 32x32 = 1024 shown; label supplied origin |
| 38 | theory/aegt_402_recalculation_2026-12-09.md | 47 | GENERATIVE | lens route as a count: 2.553 steps, whole-step caps 247.25/554.09: math shown |
| 39 | theory/cmb_bubble_overlap_2026-12-09.md | 1,19,22–24,29,33,35–37,42,84,86,102,112 | METAPHORICAL | universe-spheres / bubble picture: supplied premise, no count produced |
| 40 | theory/cmb_bubble_overlap_2026-12-09.md | 12 | OTHER | file path token |
| 41 | theory/cmb_bubble_overlap_2026-12-09.md | 25–26,88,93,117 | CLAIMED-GENERATIVE-UNSHOWN | 'spectrum contains the number of other spheres ... readable as harmonics': no mapping shown |
| 42 | theory/cmb_bubble_overlap_2026-12-09.md | 41,46 | GENERATIVE | contact patch / lens 4pi*32*1 = 402.12: math shown |
| 43 | theory/cmb_bubble_overlap_2026-12-09.md | 48 | GENERATIVE | N_complete = 64 completed transfers, one per ring step: math shown |
| 44 | theory/cmb_bubble_overlap_2026-12-09.md | 53–54,60 | GENERATIVE | K = F - 1 counting rule, integer output: math shown (peak criterion asserted) |
| 45 | theory/egt-core-reduction.md | 145 | OTHER | Dyson spheres: unrelated |
| 46 | theory/horizon_compression_ratio_2026-12-09.md | 4,20,25–26,29,37,44,48,53,56,58,64,75–76,104,120,177 | GENERATIVE | shell = count index; count-out/count-in, no distinguished shell: math shown (null result) |
| 47 | theory/horizon_compression_ratio_2026-12-09.md | 165 | OTHER | 'spherical rate' label |
| 48 | theory/life_reversal_2026-12-09.md | 97 | GENERATIVE | count-out = count-in at every shell: cited count result |
| 49 | theory/maxwell_strip_gauss_2026-12-09.md | 3,18,140,142,144 | OTHER | 'spherical kernel' label (line 3 carries lambda = 0.001: asserted) |
| 50 | theory/maxwell_strip_gauss_2026-12-09.md | 4,28,54,110 | OTHER | 'sphere cannot run without it': foundational-test rule, a criterion not a count |
| 51 | theory/maxwell_strip_gauss_2026-12-09.md | 26 | GENERATIVE | radial shells, landmarks, 32 steps per half-cycle: supplied ring, math in 3.2 |
| 52 | theory/maxwell_strip_gauss_2026-12-09.md | 33,71,93,95,99,101,107 | GENERATIVE | Mersenne shell occupancy o_n = 2^(n-1), M_n = 2^n - 1: math shown |
| 53 | theory/maxwell_strip_gauss_2026-12-09.md | 35,72 | METAPHORICAL | Euclidean sphere (divergence theorem) [asserted] |
| 54 | theory/maxwell_strip_gauss_2026-12-09.md | 61 | OTHER | shell index definition |
| 55 | theory/maxwell_strip_gauss_2026-12-09.md | 98,150 | CLAIMED-GENERATIVE-UNSHOWN | 'flux through the boundary of shell n': interpretation [asserted] |
| 56 | theory/maxwell_strip_gauss_2026-12-09.md | 134 | GENERATIVE | 64-step rotation sums to zero (closure): math shown |
| 57 | theory/maxwell_strip_induction_2026-12-09.md | 3,18,86,136 | OTHER | 'spherical kernel/rate' label |
| 58 | theory/maxwell_strip_induction_2026-12-09.md | 4,28,54,108,131 | OTHER | foundational-test rule |
| 59 | theory/maxwell_strip_induction_2026-12-09.md | 26,33,71 | GENERATIVE | radial shells, Mersenne occupancy: math shown |
| 60 | theory/maxwell_strip_induction_2026-12-09.md | 35,72 | METAPHORICAL | Euclidean sphere [asserted] |
| 61 | theory/maxwell_strip_induction_2026-12-09.md | 61 | OTHER | shell index definition |
| 62 | theory/maxwell_strip_induction_2026-12-09.md | 100,144 | OTHER | shell index motion per completion: missing input, no count |
| 63 | theory/maxwell_strip_induction_2026-12-09.md | 121 | GENERATIVE | enclosed count changes by completions landing inside shell <= n: transfer count shown |
| 64 | theory/maxwell_strip_lorentz_2026-12-09.md | 3,18,116 | OTHER | 'spherical kernel' label |
| 65 | theory/maxwell_strip_lorentz_2026-12-09.md | 4,28,54 | OTHER | foundational-test rule |
| 66 | theory/maxwell_strip_lorentz_2026-12-09.md | 26,33,71 | GENERATIVE | radial shells, Mersenne occupancy: math shown |
| 67 | theory/maxwell_strip_lorentz_2026-12-09.md | 35,72 | METAPHORICAL | Euclidean sphere [asserted] |
| 68 | theory/maxwell_strip_lorentz_2026-12-09.md | 61 | OTHER | shell index definition |
| 69 | theory/maxwell_strip_lorentz_2026-12-09.md | 103 | OTHER | radial shells give one index, no transverse axis: negative statement |
| 70 | theory/schwarzschild_reduction_2026-12-09.md | 3,43 | OTHER | 'spherical rebuild' label |
| 71 | theory/schwarzschild_reduction_2026-12-09.md | 21,46,49,57–58,62,71–72,74,91,96,112,115,123,131,133,146,153,155 | GENERATIVE | shell = count index; o_n, M_n, count-out = count-in identity: math shown (null result) |
| 72 | theory/separation_boundary_2026-12-09.md | 36 | CLAIMED-GENERATIVE-UNSHOWN | 'flux through the boundary of shell n' cited as interpretation [asserted] |
| 73 | theory/sphere_discrete_integration_2026-12-09.md | 1,18 | CLAIMED-GENERATIVE-UNSHOWN | supplied claim 'the sphere is the running sum ... each frame is one count'; the file finds it asserted |
| 74 | theory/sphere_discrete_integration_2026-12-09.md | 3,12,15,151,210 | OTHER | label key / seal path tokens |
| 75 | theory/sphere_discrete_integration_2026-12-09.md | 25–27,128–129 | CLAIMED-GENERATIVE-UNSHOWN | quoted record statements: 'sphere falls out of arranging counts', 'closes by shape, no count needed' [asserted] |
| 76 | theory/sphere_discrete_integration_2026-12-09.md | 30–32,34,64,66,123,127,130–131 | GENERATIVE | 1024 pairings, frame cells 2048/1024, lens 4pi*32: math shown |
| 77 | theory/sphere_discrete_integration_2026-12-09.md | 62,117 | CLAIMED-GENERATIVE-UNSHOWN | verdict lines: second family and area not generated by accumulation [asserted] |
| 78 | theory/sphere_discrete_integration_2026-12-09.md | 138,140,155,186 | OTHER | hinge / supplied-text mentions |
| 79 | theory/sphere_discrete_integration_2026-12-09.md | 158,179,187,196 | GENERATIVE | lens 4piRh = 128pi; whole-step and integer (R,k) tests: math shown |
| 80 | theory/sphere_discrete_integration_2026-12-09.md | 208,214,243,250–251 | CLAIMED-GENERATIVE-UNSHOWN | t96u 'spherical form, the count closes on itself': supplied, not shown |
| 81 | theory/spherical_promotion_2026-12-08.md | 1,12,18,21,56,113 | OTHER | 'spherical' = phase-law label / session name |
| 82 | theory/spherical_promotion_2026-12-08.md | 36,105 | GENERATIVE | lens 4pi*32*1 = 402.12, area at rho = sqrt(32): math shown |
| 83 | theory/spherical_promotion_2026-12-08.md | 44 | CLAIMED-GENERATIVE-UNSHOWN | 'each shell defined by completed rotation count' [asserted] |
| 84 | theory/spherical_promotion_2026-12-08.md | 51 | CLAIMED-GENERATIVE-UNSHOWN | 'sphere closes by shape, no count needed' [asserted] (denies a count) |
| 85 | theory/spherical_promotion_2026-12-08.md | 111 | OTHER | path token |
| 86 | theory/two_rocks_core_derivation_2026-12-08.md | 6,146,174 | OTHER | 'spherical' = phase-law label |
| 87 | theory/two_rocks_core_derivation_2026-12-08.md | 73–74,76,234 | GENERATIVE | shell occupancy 2^(n-1), flux share 2^-n: math shown |
| 88 | theory/two_rocks_core_derivation_2026-12-08.md | 91,251 | CLAIMED-GENERATIVE-UNSHOWN | '128 as seven-shell depth' [asserted] |
| 89 | theory/two_rocks_core_derivation_2026-12-08.md | 93,232,290 | METAPHORICAL | Euclidean sphere area 4pi rho^2 [asserted] import |
| 90 | theory/two_rocks_core_derivation_2026-12-08.md | 144 | OTHER | shell index definition [supplied] |
| 91 | theory/two_rocks_core_derivation_2026-12-08.md | 166 | CLAIMED-GENERATIVE-UNSHOWN | 'the sphere falls out of arranging counts ...' [supplied]; content [asserted] |
| 92 | theory/two_rocks_core_derivation_2026-12-08.md | 229 | CLAIMED-GENERATIVE-UNSHOWN | 'shell depth where lens fraction becomes indistinguishable' [asserted] |

## 5. Reduction status of the GENERATIVE uses

Test script: box /workspace/egt_audit/sphere_survey/survey_check.py (SHA-256 78a9f8c542fe2ab543d6716104abe69521d19fca49344313878a1e473e0d83b5), output survey_check.out (SHA-256 699e80dda57ac6bc329dd01e2ec9e1adf9ab7be07fc926e986115d1f02ba4ee1).

| # | Generative use (files:lines) | Count produced | Inputs | Reduction to E(A,B) = (A∪B, ∅) |
|---|---|---|---|---|
| G1 | 64 steps per closure; 64-step rotation sums to zero (maxwell_strip_gauss 26, 134) | 64 steps; S_64 = 0 (\|S_64\| = 4.3e−15) | Δρ = 1/16, Δφ = π/32, ρ = 4 [supplied ring] | SUPPLIED. 64 = 4/(1/16) is arithmetic on supplied ring numbers. The axiom gives a count of completed transfers (2.1 "each completed transfer is one count" [supplied]), not a step subdivision of a rotation. |
| G2 | Shell occupancy o_n = 2^(n−1), M_n = 2^n − 1 (maxwell_strip_gauss 33, 71, 93, 95, 99, 101, 107; induction 26, 33, 71; lorentz 26, 33, 71; schwarzschild 46, 71, 72; two_rocks_core 73, 74, 76, 234) | 1, 2, 4, 8, 16, 32, 64 | 2^n − 1 overlap rule [supplied]; product rule and doubling rule imported (two_rocks_core 2.5, 2.6) | SUPPLIED. The shell is a count index. The count comes from the Mersenne rule, not from a sphere. The record says neither step comes from the axiom alone. |
| G3 | count-out = count-in at every shell (schwarzschild, horizon, life_reversal 97) | identity at every n: o_(n+1) = 2^n = 1 + M_n | "own = 1 count" [asserted reading]; Mersenne rule [supplied] | SUPPLIED. Null result: no shell is selected (derived in those files). |
| G4 | 1024 = 32 × 32 pairings; also 16 × 64 (aegt_402_recalculation 28, 30, 31, 34, 47, 57, 182, 183, 187; sphere_discrete_integration 30, 34, 64, 66, 130) | 1024 | 32 steps per half-cycle [supplied]; pairing rule [supplied] | SUPPLIED. Two closed shells of 64 steps give 64 × 64 = 4096. Nothing selects 32 × 32. |
| G5 | Frame cells: polar 32 × azimuth 64 = 2048; 16 × 64 = 1024 (sphere_discrete_integration 64, 66, 127) | 2048, 1024 | ring step [supplied]; second angle family [asserted] | SUPPLIED. The second family is not derived from the first ring (sphere_discrete_integration §4). |
| G6 | Cos-difference (band) weights summing to 4π (sphere_discrete_integration §5) | Σ_j (cos θ_j − cos θ_(j+1)) = 2; × 2π = 4π, exact at every N tested | cos, azimuth 2π, zone-area theorem [asserted: Euclidean] | SUPPLIED. The band rule is the inserted Euclidean measure. Unit weight per cell gives S = 2048, a count, not an area. |
| G7 | Lens of two caps: 4π·R·h, R = 32, h = 1 → 402.1239 = 128π; sphere area at ρ² = 32 (spherical_promotion 36, 105; cmb_bubble_overlap 41, 46; sphere_discrete_integration 31, 32, 123, 158, 179, 187, 196; cosmic_em_gravity 1194; aegt_402_recalculation 26, 45) | 402.1239 | R = 32, h = 1, Euclidean 4π [supplied/asserted] | SUPPLIED. The cap half-angle is 2.553 polar steps, not a whole count. Whole-step caps give 247.25 and 554.09. |
| G8 | N_complete = 64 completed transfers at a contact patch (cmb_bubble_overlap 48) | 64 | ring [supplied]; 64 as threshold [asserted] | SUPPLIED. "Completed transfer = one merge E(A,B)" [supplied canon operator]; the threshold is asserted. |
| G9 | K = F − 1 overlapping spheres from harmonic families in ℓ (cmb_bubble_overlap 53, 54, 60) | integer K | peak criterion and ε = 0.05 [asserted]; ℓ is a count [derived] | SUPPLIED/ASSERTED. The file records that no map from a neighbor sphere to a harmonic family in ℓ exists (line 93). |

Result: 0 of 9 generative uses REDUCE to the axiom. All are SUPPLIED; G3, G8 and G9 also carry an asserted choice. The sphere is a count index or a geometric object in every case, and the count comes from the ring (steps), the Mersenne rule (occupancy) or a supplied threshold.

## 6. Which generative uses survive the strip, and which are asserted

- Survive as arithmetic, given their supplied inputs [derived arithmetic, inputs supplied]: G1 (64 = 4/(1/16)), G2 (o_n = 2^(n−1)), G4 (32 × 32 = 1024), G5 (32 × 64 = 2048), G6 (band weights sum to 2), G7 (4π·32 = 128π).
- Survive the strip to the axiom alone: none.
- Asserted: the generative role of the sphere itself. Record statements: "The sphere falls out of arranging counts by magnitude on a closed surface where rotation must return" (two_rocks_core_derivation_2026-12-08.md:166, content [asserted]); "The sphere closes by shape — no count needed" (spherical_promotion_2026-12-08.md:51 [asserted]); "the sphere is the running sum of fixed angular steps … the sphere emerges from accumulation, not from postulation" (sphere_discrete_integration_2026-12-09.md:18, supplied text; verdict at line 117: the area is not generated by the accumulation, the claim is asserted); "each shell defined by completed rotation count" (spherical_promotion_2026-12-08.md:44 [asserted]).
- The claim in the supplied text, "the sphere as the rule underneath — producing counting, integers, transfer", is [asserted] on this survey: no file derives a count from a sphere without a supplied ring, Mersenne rule or threshold.

## 7. Metaphorical usage

The picture uses are: cosmological bubbles and Hill spheres (cosmic_em_gravity.py, galactic_em_gravity.py, solar_em_gravity.py: "THE BUBBLE", "bubbles touching"), universe-spheres for the CMB (cmb_bubble_overlap_2026-12-09.md:19–24, supplied premise), the standoff shell at ρ = 2.5 (derive_rstar_standoff.py, derive_triadic_force.py), N points in a sphere (derive_gravity_from_Cr.py), surgery hemispheres (poincare_Cr_no_surgery.py, drafts-unpublished/millennium-problems-Cr-2026-08-08.md), the round-sphere limit (lightning-equalization/EGT_COMPLETIONS_ADDENDUM.md:46), and the Euclidean sphere area 4πρ² as an asserted import (two_rocks_core_derivation 93, 232, 290; maxwell_strip files 35, 72). None of these produces a count from the sphere. The CMB file itself records that the universe-sphere premise has no radius or count in the record (line 112).

## 8. Record conflicts

- RC-1: "The sphere is the running sum … each added frame is one count" (supplied, sphere_discrete_integration:18) versus "The sphere closes by shape — no count needed" (spherical_promotion:51 [asserted]). One says the sphere is a count; the other says it needs no count.
- RC-2: two_rocks_core 3.6 (line 166) says the sphere falls out of arranging counts [supplied]; the same line says the content is [asserted] and no step derives a sphere.
- RC-3: Mersenne shell occupancy o_n = 2^(n−1) grows ×2 per shell; a frame lattice with fixed angular step has 2048 cells at every radius (sphere_discrete_integration:127, RC2). The two shell counts are different objects.
- RC-4: 1024 as frame-pair count arises as 32 × 32 and as 16 × 64; no rule selects one (sphere_discrete_integration:68, 130).
- RC-5: the lens route to 128π (R = 32, h = 1) is 2.553 polar steps, not a whole count; the pairing route 1024 is whole but rests on half-cycles.
- RC-6: "flux through the boundary of shell n" is an interpretation of a count difference (maxwell_strip_gauss 98, 150 [asserted]); the axiom defines no transfer-crossing operator (separation_boundary:36).
- RC-7: the two-sphere origin of 128π (aegt_402_recalculation, supplied correction t90u) versus the count test: 1024 requires half-cycles and π/8 is 4 steps, 1/16 of a closure.

## 9. Missing counts

- M-1: a derivation of a step count per closure from the axiom (why 64).
- M-2: a derivation of the second angle family from the first ring.
- M-3: a map from shell index n to ρ or to a sphere radius R (schwarzschild:49; sphere_discrete_integration:138).
- M-4: a rule selecting 32 × 32 over 16 × 64 for 1024.
- M-5: a whole step count for the lens cap depth h = 1 on R = 32.
- M-6: a map from a neighbor sphere to a harmonic family in ℓ (cmb_bubble_overlap:93).
- M-7: a count form of "the sphere emerges from accumulation" (sphere_discrete_integration §6).

## 10. claude-memory (reference only, 0753184)

120 files match the scan pattern, 718 lines. 94 files are business data (648 lines) where "shell", "sphere" or "bubble" is a substring of a personal or company name. Of the rest: command-shell or unrelated "shell" 43 lines; software tool name Bubblewrap 5; heliosphere, ionosphere, magnetosphere, atmosphere as a region 11; bubble picture 2 (journal/2026-08.md:590, 646, Hill spheres overlap); "spherical" phase-law label 2 (journal.md:3322, 3340). No claude-memory line uses the sphere as an operator producing a count. Two sealed-core files are hit only by the "heliosphere" substring (canon_egt_two_postulates.md:99, egt_reconstruction_from_two_rocks.md:69); they are not edited. No redis-snapshot file is among the hits.

## 11. Check output

```
== C1 closure / ring counts (supplied ring) ==
steps per closure: (4)/(1/16) = 64 ; 64*(pi/32) = 6.283185307179586 = 2pi = 6.283185307179586
|S_64| = 4.284282359390258e-15
== C2 Mersenne shell occupancy ==
o_n = 2^(n-1): [1, 2, 4, 8, 16, 32, 64, 128] ; M_n = 2^n - 1: [1, 3, 7, 15, 31, 63, 127, 255]
o_(n+1) = 1 + M_n : True
count-out = count-in at every shell: o_(n+1) vs own+accumulated 1+M_n: [(2, 2), (4, 4), (8, 8), (16, 16)]
== C3 pairings ==
32*32 = 1024 ; 16*64 = 1024 ; 64*64 = 4096 ; 32*64 = 2048
== C4 frame cells on the sphere ==
polar 32 x azimuth 64 = 2048 ; mean solid angle per cell 4pi/2048 = 0.006135923151542565
== C5 cos-difference weights (band rule) ==
N=  1: sum of band weights = 2.000000000000; x 2pi = 12.566370614359; 4pi = 12.566370614359
N=  2: sum of band weights = 2.000000000000; x 2pi = 12.566370614359; 4pi = 12.566370614359
N=  4: sum of band weights = 2.000000000000; x 2pi = 12.566370614359; 4pi = 12.566370614359
N=  8: sum of band weights = 2.000000000000; x 2pi = 12.566370614359; 4pi = 12.566370614359
N= 32: sum of band weights = 2.000000000000; x 2pi = 12.566370614359; 4pi = 12.566370614359
N= 64: sum of band weights = 2.000000000000; x 2pi = 12.566370614359; 4pi = 12.566370614359
telescoping: sum_j (cos th_j - cos th_{j+1}) = cos0 - cos pi = 2 exactly; 2 x 2pi = 4pi. Both 2pi (azimuth) and cos are supplied transcendental / trigonometric content.
== C6 lens ==
cap half-angle rad 0.2506556623361308 in ring steps 2.5531576111851666
== C7 sphere area ==
4pi*rho^2 at rho^2=32: 402.1238596594935 ; 128pi: 402.1238596594935
== C8 Mersenne occupancy vs frame lattice (RC) ==
o_n grows x2 per shell; frame lattice cell count 2048 is the same at every radius
```

## 12. Not used

α/137 is not used. The quadratic X² − 137X + 402 = 0 is circular and is not used. λ = 0.001 [asserted] appears only as a label in maxwell_strip file headers (line 3) and is not used. No time quantity, no c and no velocity dimension appear in any expression of this note. No sealed file is edited.

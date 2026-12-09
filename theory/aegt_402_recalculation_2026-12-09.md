# A_EGT recalculation note: 402.3 (flat-frame fit) and 402.1239 = 128π (two-sphere overlap)

Date: 2026-12-09. Scope: one labeled note. Nothing else in either repo is edited by this file. Sources: freeemc2/EGT-Revolution-OS at edabb5d and freeemc2/claude-memory at 0753184, read-only.

Labels: [supplied] given as input, not derived here. [asserted] stated without a proof. [derived] follows from the inputs by arithmetic or counting. [fitted] a value chosen or tuned to match a target. [open] unresolved. Rules sealed before any file was read: SHA-256 4ff76eef6a4b61db91ead5783b70177747c3da1ce57bfbf9bee6b8d03f23552c, 06:18:28 EST, 2026-12-09 (box path /workspace/egt_audit/aegt_402_recalc/SEALED_RULES.md). No time quantity, no c, no velocity dimension appears in any expression below; ordering is count ordering.

## 1. Supplied correction (t90u, verbatim)

"Do NOT frame 402.3 as retired. Brian's correction: 402 is recalculated, not retired. The number 402.1239 = 128*pi comes from the interaction between TWO spheres — 1024 pairings (the overlap count of two closed shells) times pi/8 (the closure). The X in 402x marked the slice reading; the spherical form makes the two-sphere interaction explicit. Rewrite item 4 as a RECALCULATION note: 402.3 was a flat-frame fitting artifact, the true value is 402.1239 from the two-sphere overlap, and every file carrying 402.3 as a target should be annotated with the two-sphere origin, not marked retired."

Earlier framing in t89u item 4 (superseded by the correction above): 402.3 was never derived, it was an AI artifact fitting a target, and the X marker meant slice, not sphere.

## 2. The recalculation

| Quantity | Value | Label |
|---|---|---|
| 1024 × π/8 | 402.1238597 | [derived] arithmetic |
| 128π | 402.1238597 | [derived]; equals the line above to 1e-12 |
| 402.3 − 128π | 0.1761403 | [derived] arithmetic |
| δ = 128π − 402.3 | −0.1761403 (relative −4.378e−4) | [derived] arithmetic; δ has no geometric meaning shown |
| 402.3 / (π/8) | 1024.4485 (nearest integer 1024, residual 0.4485) | [derived] arithmetic |
| 402.3 / π | 128.0561 (not an integer) | [derived] arithmetic |
| 402.3 | flat-frame fitting value | [fitted] / flat-frame artifact (supplied correction) |
| 402.1239 = 128π as the two-sphere value | 1024 pairings × π/8 | origin [supplied]; the arithmetic is [derived] |

Equivalent forms of the same number (all [derived] arithmetic, none an independent origin): 4096 × π/32; 64 closures × 2π; 32 × 4π; 4π·R·h with R = 32, h = 1 (two caps of depth 1, shells 62 apart, spherical_promotion_2026-12-08.md:36); 4πρ² at ρ² = 32 (spherical_promotion_2026-12-08.md:105, Euclidean area 4πρ² [asserted]).

## 3. Count test T1: "1024 = overlap count of two closed shells"

- 32 steps per half-cycle on shell A × 32 on shell B = 1024 ordered pairings [derived] (arithmetic; the half-cycle count 32 and the pairing of one A-step with one B-step are [supplied]). Also 1024 = 2^10 = 16·64 = 16·16·4 = 4096/4 [derived] arithmetic.
- For two closed shells, one closure is 64 steps, so ordered pairings are 64 × 64 = 4096, not 1024. 1024 is the half-cycle product. The word "closed shell" does not select 32 over 64 [open].
- The Mersenne overlap rule gives M_10 = 2^10 − 1 = 1023, not 1024; 1024 = o_11 = 2^10 is an occupancy, not an overlap count [derived] arithmetic. The overlap-count reading is not recovered from the rule E(A,B) = (A∪B, ∅).
- Selection test (check output, section 10): with weight π/8 only N = 1024 lands on 128π; N = 256 gives 100.531, N = 2048 gives 804.248, N = 4096 gives 1608.495. The earlier record (two_rocks_core_derivation_2026-12-08.md:55) states that only the multiplier 4 reaches the target value in the quarantined 256 path. 1024 = 4 × 256, so the half-cycle product reproduces that multiplier by count; whether 32 × 32 was chosen for that reason is [open].
- Result: "1024 = overlap count of two closed shells" is [supplied]. It reduces to a count (32 × 32) only with two inputs that are themselves [supplied]: 32 steps per half-cycle, and half-cycles as the shell's count. It does not reduce from the axiom.

## 4. Count test T2: π/8 as "the closure"

- Step Δφ = π/32. π/8 = 4 steps [derived]. One closure is 2π = 64 steps (ρ = 4). π/8 = 1/16 of a closure [derived] arithmetic. In ρ, π/8 is the phase at ρ = 0.25 (φ = πρ/2).
- The ring canon names π/8 the lobe at ρ = 0.25 (two_rocks_core_derivation_2026-12-08.md:44, 49, 152, 164). It names 2π, 64 steps, the closure. So "closure" for π/8 is not the ring-canon naming.
- Record conflict RC-1: the supplied correction says "pi/8 (the closure)"; the ring canon says closure = 64 steps = 2π and π/8 = lobe (4 steps). Both are recorded; no choice is made here. In counts, the product 1024 × 4 steps = 4096 steps = 64 closures, so the product is a whole number of closures (64) either way [derived].

## 5. Slice versus sphere

- Slice reading [supplied]: 128π = 1024 × π/8 is a sum of phase angles, 64 closures of 2π. Quantity type: angle, a sum over pairings.
- Sphere reading [supplied]: 128π = 4π × 32 = lens surface 4πRh with R = 32, h = 1, or the area 4πρ² at ρ² = 32. Quantity type: area in step-units squared.
- The two readings give the same number. The slice reading is a sum of angles; the sphere reading is an area. Equality of the two numbers is [derived] arithmetic; that one is the origin of the other is [open]. The two routes agree because 1024/32 = 32 = R: the half-cycle step count and the shell radius are both 32, and that coincidence is [open].
- Lens route as a count (theory/sphere_discrete_integration_2026-12-09.md at 1bf2004, §7 and the t95u section): two caps of depth 1 on R = 32 have half-angle 2.553158 steps, not a whole count. Whole-step caps on R = 32 give lens areas 247.25 (2 steps) and 554.09 (3 steps), not 402.12. 1024 emerges as 32 × 32 and as 16 × 64; the rule selecting one is not supplied. The lens route therefore does not reduce to a whole step count at R = 32; the pairings route does (32 × 32) but rests on the half-cycle choice (section 3). Both are recorded [open].
- "The X in 402x marked the slice reading" is [supplied]. Record conflict RC-2: claude-memory provenance_aegt_402_origin.md:84 and canon_egt_two_postulates.md:69 read the X as the unknown exact digits behind the round 402.3 ("the exact X in 402.x is OPEN"). Both readings are recorded. The two-sphere value gives a candidate for the exact value, 402.1239 [supplied].

## 6. Status of each claim

| Claim | Label |
|---|---|
| 402.3 is a flat-frame fitting value | [fitted] / flat-frame artifact (supplied correction) |
| 402 is recalculated, not retired | [supplied] |
| 402.1239 = 128π = 1024 × π/8 | arithmetic [derived] |
| 1024 pairings = overlap count of two closed shells | [supplied]; count 32 × 32 [derived] from [supplied] inputs |
| π/8 is "the closure" | [supplied]; conflicts with ring canon (RC-1) |
| the 402-as-amplification reading (a dimensionless ratio) | [asserted]; the sphere reading gives an area in step² units (hinge H-3) |
| the scale-ladder reading 402.3^23.59 ≈ 2.72e61 | the exponent solving A^x = 2.72e61 is 23.5874 for 402.3 and 23.5891 for 128π; both round to 23.59, so the ladder does not discriminate between the two values [derived] arithmetic |

## 7. Files carrying 402.3 (as target, derivation or mention)

Patterns: "402.3", "128π − δ" and "128*pi - delta"; also scanned (not carriers on their own): "402.30", "A_EGT", "402.1239", "402.163". Result: 60 carrier files, 190 distinct hit lines (EGT-Revolution-OS 24 files, 66 lines; claude-memory 36 files, 124 lines). One false positive excluded: code/teensy_ads1256/data/xor_td_sweep_v1_20261127_095717/xor_td_sweep_v1.json line 5504 is a data value −402.3. Types, with a file holding several types shown by its principal type first: MENTION 33, TARGET 17, DERIVATION 6, TARGET/MENTION (sealed core) 4 (principal types). Class: A 19, B 5, C 5, D 16, E 5 sealed, F 1, G 6, H 1, I 2. Class key is in ANNOTATION_PROPOSAL.md (box path /workspace/egt_audit/aegt_402_recalc/ANNOTATION_PROPOSAL.md; the proposal text per file is in that file, summarized here by class): A insert a one-line two-sphere note; B code comment; C replace "retired" wording with "recalculated"; D no edit (log, archive, summary, snapshot, retracted); E sealed, excluded; F JSON sibling key; G annotation beside a recorded derivation path; H LaTeX comment and footnote; I note below a prediction row, prediction text unchanged.

Sealed and excluded from proposed edits: claude-memory CANON_CONSTITUTION.md, LEDGER_COILS_READONLY.md, canon_egt_two_postulates.md, egt_canonical_anchor.md (immutable core listed in CANON_MANIFEST.md) and CANON_MANIFEST.md itself (hash manifest). The Lesson 2 prediction hash bec9883d… does not occur in either clone. The file archive/redis_snapshot_pre_sterilization_2026-10-09.json is listed by line numbers only; its content is not quoted. cr_mesh script files were not read for content; code/cr_mesh/BASELINE_2026-08-29.md line 64 only.

No annotation is applied by this note. Annotating any file in the table needs a separate approval of the named list.

| # | Repo | File | Hit lines | Type | Sealed | Class |
|---|---|---|---|---|---|---|
| 1 | EGT-Revolution-OS | README.md | 32 | TARGET; DERIVATION-claim |  | A |
| 2 | EGT-Revolution-OS | _ai_artifacts_archive/ARCHIVE_NOTICE.md | 58 | MENTION; TARGET |  | D |
| 3 | EGT-Revolution-OS | _ai_artifacts_archive/GEMINI_SYNC_KERNEL.md | 20 | MENTION; TARGET |  | D |
| 4 | EGT-Revolution-OS | _ai_artifacts_archive/MEMORY_BANK.md | 14 | MENTION; TARGET |  | D |
| 5 | EGT-Revolution-OS | _ai_artifacts_archive/PY_EGT_package_structure.md | 259,291,434,710,720,896,897 | MENTION; TARGET |  | D |
| 6 | EGT-Revolution-OS | _ai_artifacts_archive/kernel_v56_boot_protocol.md | 7 | MENTION; TARGET |  | D |
| 7 | EGT-Revolution-OS | code/connectivity_amplification_v2.py | 273,288,304,412 | TARGET (code constant / fit target) |  | B |
| 8 | EGT-Revolution-OS | code/cosmic_em_gravity.py | 986,1170,1183,1184,1186,1187,1189,1208 | MENTION (uses word "retired") |  | C |
| 9 | EGT-Revolution-OS | code/cr_mesh/BASELINE_2026-08-29.md | 64 | TARGET |  | A |
| 10 | EGT-Revolution-OS | code/derive_triadic_force.py | 7,18 | TARGET (code constant / fit target) |  | B |
| 11 | EGT-Revolution-OS | code/egt-kernel-v56_1.cpp | 8,20 | TARGET (code constant / fit target) |  | B |
| 12 | EGT-Revolution-OS | code/millennium_problems_Cr.py | 236 | TARGET (code constant / fit target) |  | B |
| 13 | EGT-Revolution-OS | drafts-unpublished/millennium-problems-Cr-2026-08-08.md | 493,508 | TARGET |  | A |
| 14 | EGT-Revolution-OS | hardware/README.md | 7 | TARGET |  | A |
| 15 | EGT-Revolution-OS | hardware/dragons-eye/config.md | 5 | TARGET |  | A |
| 16 | EGT-Revolution-OS | predictions/README.md | 19 | TARGET (prediction row) |  | I |
| 17 | EGT-Revolution-OS | predictions/verification-matrix.md | 27,59 | TARGET (prediction row) |  | I |
| 18 | EGT-Revolution-OS | theory/README.md | 7,12 | TARGET |  | A |
| 19 | EGT-Revolution-OS | theory/egt-constants.json | 2 | TARGET |  | F |
| 20 | EGT-Revolution-OS | theory/egt-main.tex | 17,49,51,55 | TARGET; DERIVATION-claim |  | H |
| 21 | EGT-Revolution-OS | theory/maxwell_strip_gauss_2026-12-09.md | 34 | MENTION (uses word "retired") |  | C |
| 22 | EGT-Revolution-OS | theory/maxwell_strip_induction_2026-12-09.md | 34 | MENTION (uses word "retired") |  | C |
| 23 | EGT-Revolution-OS | theory/maxwell_strip_lorentz_2026-12-09.md | 34 | MENTION (uses word "retired") |  | C |
| 24 | EGT-Revolution-OS | theory/two_rocks_core_derivation_2026-12-08.md | 57,61,63,64,89,216,217,221,241,246,247,249,278,279,281,305,309,310,314 | MENTION (uses word "retired") |  | C |
| 25 | claude-memory | CANON_CONSTITUTION.md | 21 | TARGET/MENTION (sealed canon core) | SEALED | E |
| 26 | claude-memory | CANON_MANIFEST.md | 27 | MENTION (hash manifest of sealed core) | SEALED | E |
| 27 | claude-memory | LEDGER_COILS_READONLY.md | 33 | TARGET/MENTION (sealed canon core) | SEALED | E |
| 28 | claude-memory | QUARANTINE_REGISTRY.md | 133,157 | MENTION |  | A |
| 29 | claude-memory | abstracts.md | 1010,1012,1014,1016,1026,1066,1075 | MENTION (log/summary/archive) |  | D |
| 30 | claude-memory | archive/project_code_mesh_campaign.md | 80 | MENTION (log/summary/archive) |  | D |
| 31 | claude-memory | archive/redis_snapshot_pre_sterilization_2026-10-09.json | 658,662,674,678,682,690,694,734,738,742,746,774,778,814,858,874,878,882,890,894,898,906,922,958,1062,1106,1110,1150,1174,1286,1302,1414 | MENTION (log/summary/archive) |  | D |
| 32 | claude-memory | brian/PERSONA.md | 61 | MENTION |  | A |
| 33 | claude-memory | canon_egt_two_postulates.md | 69 | TARGET/MENTION (sealed canon core) | SEALED | E |
| 34 | claude-memory | crew/identity_grok.md | 46 | MENTION |  | A |
| 35 | claude-memory | crew/savepoints/savepoint_physics_derivation_gated.md | 30 | MENTION (log/summary/archive) |  | D |
| 36 | claude-memory | egt_canonical_anchor.md | 26,28 | TARGET/MENTION (sealed canon core) | SEALED | E |
| 37 | claude-memory | egt_lexicon.md | 143 | TARGET |  | A |
| 38 | claude-memory | journal/2026-08.md | 213 | MENTION (log/summary/archive) |  | D |
| 39 | claude-memory | journal/2026-09.md | 751 | MENTION (log/summary/archive) |  | D |
| 40 | claude-memory | journal/2026-10.md | 26,28,115,203,230,259,261,265,271,285,288,323,353 | MENTION (log/summary/archive) |  | D |
| 41 | claude-memory | physics/bench/bench_aegt_nlock_coiltest_2026-10-05.md | 17 | MENTION |  | A |
| 42 | claude-memory | physics/bench/bench_rsweep_hardware_spec.md | 15 | MENTION |  | A |
| 43 | claude-memory | physics/bench/bench_test_spec_aegt_nlock_pi.md | 15,31,49 | MENTION; TARGET (test discriminator 402.3 vs N_lock*pi) |  | A |
| 44 | claude-memory | physics/bench/reference_bench_hardware.md | 44 | MENTION |  | A |
| 45 | claude-memory | physics/code/teasers/egt_core.py | 56,59 | TARGET (code constant / fit target) |  | B |
| 46 | claude-memory | physics/products/derivation_power_stabilizer_drive.md | 57,83 | DERIVATION (quarantined path as recorded); MENTION |  | G |
| 47 | claude-memory | physics/products/job_operator_convergence.md | 34,40 | MENTION |  | A |
| 48 | claude-memory | physics/review/audit_aria_bench_reduction_2026-10-05.md | 30 | DERIVATION (quarantined path as recorded); MENTION |  | G |
| 49 | claude-memory | physics/review/audit_consistency_sweep_2026-10-08.md | 13,106,114 | MENTION (log/summary/archive) |  | D |
| 50 | claude-memory | physics/review/audit_scope_canon_reduction.md | 22,42 | TARGET |  | A |
| 51 | claude-memory | physics/review/convergence_coldboot_coiltest_prediction.md | 44,45 | MENTION |  | A |
| 52 | claude-memory | physics/review/convergence_fresh_formula_rework.md | 17,52,57,80 | DERIVATION (quarantined path as recorded); MENTION |  | G |
| 53 | claude-memory | physics/review/convergence_largo_formula_rework.md | 16,27 | DERIVATION (quarantined path as recorded); MENTION |  | G |
| 54 | claude-memory | physics/review/convergence_largo_free_phi_derivation.md | 115 | DERIVATION (quarantined path as recorded); MENTION |  | G |
| 55 | claude-memory | physics/theory/derivation_aegt_402_connector.md | 36,50,79,81,128,129,136,138,139,168,169,172,173,190,191,192,193,201 | DERIVATION (quarantined path as recorded); MENTION |  | G |
| 56 | claude-memory | physics/theory/egt_rework_status.md | 85,128,143,145,254 | MENTION |  | A |
| 57 | claude-memory | physics/theory/project_egt_audit_2026-07-17.md | 20 | MENTION (log/summary/archive) |  | D |
| 58 | claude-memory | physics/theory/provenance_aegt_402_origin.md | 18,21,84,108 | MENTION |  | A |
| 59 | claude-memory | retracted/GROK_POSITION.md | 37 | MENTION (log/summary/archive) |  | D |
| 60 | claude-memory | rules/feedback_formula_condensation_drift.md | 35 | MENTION (log/summary/archive) |  | D |

Quadratic check: the string X² − 137X + 402 = 0 appears in 18 lines of the scanned files, all statements that it is not used, not a derivation, or circular (it returns any target number as a root). It carries no derivation role anywhere in the table.

## 8. Record conflicts

- RC-1: π/8 "closure" (supplied) versus π/8 lobe, closure 2π = 64 steps (ring canon). Section 4.
- RC-2: "X marks the slice reading" (supplied) versus the X as the unknown exact digits of 402.x (claude-memory provenance_aegt_402_origin.md:84, canon_egt_two_postulates.md:69). Section 5.
- RC-3: "402 is not retired" (supplied) versus "retired" wording in 5 repo files: code/cosmic_em_gravity.py (986, 1187, 1208), theory/maxwell_strip_{gauss,induction,lorentz}_2026-12-09.md (34), theory/two_rocks_core_derivation_2026-12-08.md (60, 63, 89, 91, 92, 96, 241, 277, 314). Proposed rewording is class C in ANNOTATION_PROPOSAL.md.
- RC-4: README.md:32 gives "δ ≈ 0.1239". The arithmetic is δ = 128π − 402.3 = −0.1761403; 0.1239 is the fractional part of 402.1239 [derived].
- RC-5: claude-memory sealed core (egt_canonical_anchor.md, CANON_MANIFEST.md) records 402.3 as restored canon as a scale-ladder number, with the 128π = N_lock·π path quarantined; physics/theory/derivation_aegt_402_connector.md:36 gives 402.163 (a ratio recorded there as a tautology) as the exact number. The supplied correction gives 402.1239 as the value and the two-sphere overlap as the origin. These are different claims about origin and value; none is chosen here. In claude-memory (CANON_MANIFEST.md:27, physics/review/convergence_largo_formula_rework.md:27) 128π appears with the origin 2^7 · π (N_lock·π), a different origin from 1024 × π/8, for the same number.
- RC-6: 402.3 / π = 128.056 and 402.3 / (π/8) = 1024.45. Both are non-integer; 128π and 1024 × π/8 give integers by construction.

## 9. Open hinges

- H-1: why half-cycles (32 × 32) and not closures (64 × 64) count the pairings, and why the weight is π/8. With weight π/8 only 1024 lands on 128π; whether the choice was fixed by count or by the target is [open].
- H-2: slice (angle sum) versus sphere (area) as the origin of 128π. Same number, different quantity type.
- H-2b: the lens depth h = 1 on R = 32 is 2.553 polar steps (no whole count), while 1024 pairings is a whole count. The two routes to 128π meet only in the number, not in a shared step count [open].
- H-3: dimension of A_EGT. The sphere reading is an area in step² units; "402× amplification" is a dimensionless ratio. The conversion, for example area divided by a unit cell of 1 step², is [open].
- H-4: κ ≈ 0.637 and the A_EGT → B_res = 12.09776 fT bridge are not touched by this note [open].
- H-5: ℓ_EGT ≈ 1.15e-20 m has no derivation in any repo and is not dimensionally a length as written [open].
- H-6: 402.163 (claude-memory) versus 402.1239: 0.0391 apart, relative 9.7e-5. Which origin the exact value follows is [open].
- H-7: the sealed core says 402.3; any change to sealed text needs a separate order and a re-seal.

## 10. Check output (box: /workspace/egt_audit/aegt_402_recalc/recalc_check.py, SHA-256 f04fa42963312ca479fdece9489d32b4fa8be5f2748ffffec68fe0438c135a4b; output SHA-256 9aef31db4261428a9e5166ee2cf561cd6ab9749cac9740639f54ab92b0db417f)

```
== T3 arithmetic ==
1024*pi/8 = 402.1238597; 128pi = 402.1238597; equal: True
402.3 - 128pi = 0.1761403; delta = 128pi - 402.3 = -0.1761403
(402.3-128pi)/402.3 = 4.3783e-04 (0.0438%); 402.3/128pi - 1 = 4.3803e-04
402.3/(pi/8) = 1024.4485; nearest integer 1024 diff 0.4485
402.3/pi = 128.05607 (N_lock reading 128.056); 128pi/pi = 128
README line 32 'delta ~ 0.1239' vs 128pi-402.3 = -0.1761403 ; 402.1239 decimals .1239 is the fractional part of 128pi, not delta
== T2 pi/8 ==
pi/8 / (pi/32) = 4.0 steps; (pi/8)/(2pi) = 0.0625 of a closure; closure = 64 steps; rho = 0.25 (phi = pi*rho/2)
quarter-turn pi/2 = 16 steps; half-turn pi = 32 steps
== T1 1024 as a count ==
32*32 = 1024 | 64*64 = 4096 | 64*64/4 = 1024 | 16*16*4 = 1024 | 2^10 = 1024 | 16*64 = 1024
Mersenne M_10 = 1023 ; o_11 = 2^10 = 1024 ; M_n+1 = 1024
overlap-rule 2^n-1 with n=10 gives 1023 not 1024
unordered pairs C(64,2) = 2016 ; C(32,2) = 496 ; ordered 32x32 incl. diagonal: 1024 ; off-diagonal 32*31 = 992
1024*(pi/8) = 402.1238597 ; 4096*(pi/32) = 402.1238597 ; equal: True  [32x32 pairings x 4 steps = 64x64 pairings x 1 step]
1024 lobes of 4 steps = 4096 steps = 64.0 closures; x 2pi = 402.1238597
== lens (supplied geometry) ==
two caps 4*pi*R*h = 402.1238597 (two caps, depth h=1 each, on R=32; supplied geometry)
128pi = 32 x 4pi = 402.1238597; sphere area at rho^2 = 32: 4*pi*32 = 402.1238597; rho = sqrt32 = 5.6569; 32 = o_6 = 2^5 = 32 (labeled only)
R = 32 [supplied] and steps per half-cycle = 32 [supplied]: the lens route and the pairings route agree because 1024/32 = 32 = R (labeled only)
== scale ladder (record) ==
A=402.3000: log_A(2.72e61) = 23.5874
A=402.1239: log_A(2.72e61) = 23.5891
== candidate: 1024 from two closed shells ==
two full closures (64 steps each): 4096 ordered step pairs; two half-cycles: 1024. closed shell = 64 steps -> 1024 is not the closed-shell pair count; 1024 = 4096/4.
== selection test (does the count select 1024 without the target?) ==
256 (quarantined path)     N*(pi/8) =  100.5310  vs 128pi = 402.1239
32x32 half-cycles          N*(pi/8) =  402.1239  vs 128pi = 402.1239
64x64 closed shells        N*(pi/8) = 1608.4954  vs 128pi = 402.1239
2x1024                     N*(pi/8) =  804.2477  vs 128pi = 402.1239
with weight pi/8 only N = 1024 lands on 128pi; with weight pi/32 only N = 4096 does (same total: 4096 steps)
```

## 11. Not used

α/137 is not used. The quadratic X² − 137X + 402 = 0 is circular and is not used. λ = 0.001 [asserted] is not used. No time quantity, no c and no velocity dimension appear in any expression of this note.

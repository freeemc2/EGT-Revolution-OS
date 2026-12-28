# Non-Drift Form of A_EGT from Existing Records (2026-12-28)

## 0. Seal, scope, notation

- Pre-seal: `/workspace/egt_audit/a_egt_nondrift_2026-12-28/PRESEAL.md`, sealed 2026-12-28 07:46:07 EST before any source was opened for this run. SHA-256 `1d90576ebb1a27830b5f13f4c74a6b21394631fb766bc49dd3e3cb3e946fa436`. The seal was informed by the 2026-12-27 comparison (`9b60907`), so it is not blind.
- Conservative reading: the rounded value is EJECTED by instruction. That it is a drift artifact is a SUPPLIED premise, tested against the records.
- Existing records only. No new calculations. Arithmetic below is restated from the cited records.
- Sources: EGT-Revolution-OS, claude-memory (`425e88e`), Playground (`14619c8`), AxionResonanceLabs and freeemc2/Axion via the 2026-12-27 occurrence inventory, local audit runs, and the chat archive (message timestamps).
- Verbatim quotes: local `/workspace/egt_audit/a_egt_nondrift_2026-12-28/a_egt_nondrift_evidence.csv`, 66 rows, cited here as ND-nn. This file paraphrases quotes to keep hygiene. A `*` in a path stands for the withheld numeral.
- Notation: "rounded value" = the three-tenths canon value of A_EGT. "open form" = the integer base of A_EGT followed by an unresolved fractional part. "sim ratio" = the rate-over-strength readout of the 2025 two-rock simulation. "geometric form" = 128 Hc, including 1024 Hc/8, 256 Hc/2, N_lock Hc and D Hc/2.
- Prior-closure check: `audit/a_egt_empirical_input_record_2026-12-24.md`, `theory/core_rebuild_open_hinges_2026-12-17.md`, `theory/a_egt_derivation_attempt_2026-12-27.md`, `theory/a_egt_open_form_comparison_2026-12-27.md`. None closes A_EGT from the base layer.

## 1. Standing form

- Standing form: the open form of A_EGT. EMPIRICAL INPUT. Its fractional part is unresolved. (ND-16, ND-12, ND-49, ND-50, ND-47)
- It stands by elimination once the rounded value is ejected. The October 2026 canon names it as the open exact form while keeping the rounded value beside it (ND-16, ND-49). No later derivation run ratified it. The 2026-12-27 chat reintroduced it as a SUPPLIED premise (ND-66).
- No fixed numeric value of A_EGT is DERIVED from P1-P6 plus the Two Rocks mechanism (ND-35, `theory/a_egt_derivation_attempt_2026-12-27.md:21`, `539b16d`).
- Caveat on its own origin: the open form was produced by ChatGPT-generated Python, and the same note warns that those scripts may carry AI drift (ND-02, ND-03, `provenance_aegt_*_origin.md:44-54`). SUPPLIED caution.

## 2. What the records call drift

- `QUARANTINE_REGISTRY.md:154-157` (ND-18): verdict DRIFT on the A_EGT amplification entry. Its listed terms are the geometric form, the qubit construction, T squared as Hilbert transformation, and the three-factor product. The ruling quarantines only those derivation paths and restores the rounded value. EJECTED paths.
- `QUARANTINE_REGISTRY.md:186-189` (ND-19): verdict DRIFT on the galactic-spin-to-Hubble candidate. EJECTED as the value.
- `QUARANTINE_REGISTRY.md:130-135` (ND-36): the circular amplification rider and the 1/1000 prefactor are RETRACTED. EJECTED.
- `provenance_aegt_*_origin.md:48-54` (ND-03): an AI, asked to derive a number already found empirically, bolted on the geometric form, the power-of-two construction and kappa as a post-hoc story; the ChatGPT scripts are data that may carry AI drift. SUPPLIED account.
- `provenance_aegt_*_origin.md:74-77` (ND-05): the question was never that the number is drift, but that it is core and was mis-justified. ASSERTED.
- `brian/PERSONA.md:61` (ND-55): the older prefactor and geometric form is retracted drift. EJECTED.
- `retracted/*x.md:1` (ND-53): drift banner on the fine-structure numerology link. EJECTED.
- `tempo/2026-12-17.jsonl:33` (ND-64, user, 07:10 EST): on the flat plane the open marker was a hole that drifted per calculation. SUPPLIED.
- The rounded value itself is called a round (ND-16), a rounded-up approximation (ND-06), a rounding artifact (ND-26, retracted record), an AI artifact fitting a target (ND-29, user), a flat-frame fitting artifact (ND-30), and a fit (ND-61). The closest link to drift is the 2026-10-05 pull, which traced the rounded value to the quarantined qubit construction (ND-37); the next day's provenance note revised that tracing (ND-40, ND-05).

## 3. Provenance timeline

1. 2025-10-25: the integer value is introduced in the first EGT manuscript; the geometric form is recognized later (ND-01, `theory/six-constants-origin.md:53-55`, text from `61fed6c`, 2026-04-02). SUPPLIED account.
2. Origin account recorded 2026-10-06: the value fell out of the EM-to-gravity emergence argument (ND-39, `provenance_aegt_*_origin.md:27-40`); ChatGPT-generated Python produced the open form and every run converged on the integer base (ND-02); the open form was the origin, using NASA and NIST data (ND-06). ASSERTED account.
3. Simulation table: strength 1/1000 to 1/5 with falling amplification (ND-42, `derivation_aegt_*_connector.md:21-27`). The value is the weakest-coupling endpoint of that curve (ND-43, lines 33-35). EMPIRICAL INPUT.
4. 2025-12-28 11:02 EST: first git appearance of the rounded value, `c4db58c:kernel/v56_boot_protocol.md:4` (ND-13), then `42256b2:kernel/egt_constants.json:2` at 11:03 EST (ND-14). Committer freeemc2. Git does not show who first wrote the value. SUPPLIED.
5. 2026-07-13 08:42 EDT: `b94b9f2` moves the files into `theory/` and adds the rounded value to `README.md:32` as the geometric form minus an offset (ND-15). That arithmetic is wrong (`theory/aegt_*_recalculation_2026-12-09.md:140`). EJECTED.
6. 2026-07-23: the circular amplification rider is retracted (ND-36). EJECTED.
7. 2026-10-05: full pull of A_EGT on the ground that it traces to the qubit construction (ND-37, `journal/2026-10.md:271`). SUPPLIED, later revised.
8. 2026-10-06: the rounded value is restored as a scale-ladder property while the derivation paths stay quarantined (ND-41, `egt_canonical_anchor.md:26`; ND-38; ND-18). The same day the canon declares the fractional part of the open form open and the rounded value a round (ND-16, `canon_egt_two_postulates.md:66-69`), and quarantines the geometric form as a coincidental post-hoc fit (ND-17, lines 83-86).
9. 2026-10-06: the sim ratio is first called exact (ND-08, `derivation_aegt_*_connector.md:36-38`). Largo's accepted correction calls it a tautology from one hardcoded configuration and leaves the open form open (ND-09, ND-10, ND-12, lines 69-89).
10. 2026-10-08 to 2026-10-10: the registry entry is flagged as internally stale (ND-51); the rate-over-strength and geometric readings are both called quarantined (ND-52, `journal/2026-10.md:353`); the numerology link gets a drift banner (ND-53).
11. 2026-10-09: `retracted/GROK_POSITION.md` calls the rounded value a rounding artifact (ND-26). It states it is not a confirmation (ND-24, ND-25) and was moved to `retracted/` on 2026-10-17 because its inputs are quarantined (ND-54, `move_map.tsv:9`, `ee548bc`). SUPPLIED historical record.
12. 2026-12-09 05:05 EST: the offset formula is retired and the rounded value is kept as supplied (ND-28, `theory/two_rocks_core_derivation_2026-12-08.md:63-64`, `4c1f9a4`).
13. 2026-12-09 05:44 EST: chat calls the rounded value an AI artifact fitting a target and names the geometric form as the real number (ND-29, user). SUPPLIED.
14. 2026-12-09 06:24 EST: `ca1ddb9` records the recalculation order (ND-30, line 9). The file labels the resulting geometric value supplied and records the conflict with the open form (ND-31, line 48; ND-58, line 138). SUPPLIED.
15. 2026-12-09: the offset is ejected as a fit residual (ND-32, local `hinges/delta/delta_strip_2026-12-09.md:68-69`). EJECTED.
16. 2026-12-10 05:42 EST: the redo of `ca1ddb9` ejects the rounded value as a fit, ejects the integer base as a count, and ejects the geometric form as a derivation while keeping it as a supplied two-sphere value (ND-60, ND-61, local `rederive_2026-12-10/aegt_*_recalc/aegt_*_rederived_2026-12-10.md:45,55-56`). The sphere integration redo ejects the geometric form as a count (ND-33), and level 8 finds the offset formula not derived (ND-34, `9f7bb3d`).
17. 2026-12-14 13:34 EST: chat uses the open-form notation alongside the rounded value and offset formula (ND-62, user). SUPPLIED.
18. 2026-12-17 07:00 EST: A_EGT is EMPIRICAL INPUT with pedigree; the repo holds no measurement file for it (ND-63, `theory/core_rebuild_open_hinges_2026-12-17.md:49`, `8722dec`).
19. 2026-12-17 07:10-07:15 EST: the sphere-collision reading is proposed (ND-64) and tested. The floor selects no index for the contact count (ND-65, `theory/sphere_collision_contact_2026-12-17.md:79-80`, `464632c`). EJECTED as derived.
20. 2026-12-27: A_EGT cannot be derived from the base layer (ND-35). Chat reintroduces the open form as a premise (ND-66, user). SUPPLIED.

## 4. Candidate forms after ejecting the rounded value

| Form | Evidence | Outcome | Label |
|---|---|---|---|
| Open form | ND-16, ND-12, ND-49, ND-50, ND-47, ND-06 | Stands, by elimination | EMPIRICAL INPUT |
| Rounded value | ND-13, ND-14, ND-15, ND-41 | Ejected by instruction; recorded as round or fit | EJECTED |
| Geometric form 128 Hc | ND-17, ND-18, ND-22, ND-30, ND-31, ND-33, ND-34, ND-55, ND-61 | Quarantined as drift in October; revived 2026-12-09 as supplied; ejected as derivation 2026-12-10 | EJECTED as derivation; SUPPLIED as a candidate |
| Three-factor product | ND-17, ND-18, ND-48 | Reduces to the geometric form; DRIFT | EJECTED |
| Offset formula | ND-15, ND-28, ND-32, ND-34 | Retired; offset is a fit residual | EJECTED |
| Sim ratio and its amplitude column | ND-07, ND-08, ND-09, ND-10, ND-21, ND-42, ND-52 | Tautology from one configuration; not exact | EMPIRICAL INPUT (single readout); EJECTED as derivation |
| Amplification rider over 1/1000 | ND-36 | Circular; retracted | EJECTED |
| Bare integer base | ND-01, ND-16, ND-60 | The integer part of the open form; not reachable as a binary count | EMPIRICAL INPUT; EJECTED as count |
| Galactic spin over Hubble | ND-19, ND-21, ND-46 | DRIFT verdict; demoted consistency lead | EJECTED as the value |
| Fine-structure numerology | ND-20, ND-53 | Rejected | EJECTED |
| Scale-ladder framing | ND-11, ND-41, ND-46, ND-59 | Any nearby value reconciles; does not fix the fractional part | SUPPLIED |
| Pioneer charged-particle path | ND-21, ND-44, ND-63 | Narrative; working not located in files | ASSERTED |
| Sphere-collision contact count | ND-64, ND-65 | Floor selects no index | EJECTED as derived |
| Phase-step readings 8 and 16 | ND-27 (`54b731b`, 2026-12-08) | 8 retired; 16 supplied and internally conflicting | EJECTED / SUPPLIED |
| Other decimals | ND-56, ND-57, occurrence inventory | Hardcoded integer, refinement factors, or truncations of the geometric form | SUPPLIED |

## 5. Conflicts

1. Open form versus geometric form: October 2026 quarantines the geometric form (ND-17, ND-18); 2026-12-09 revives it (ND-29, ND-30); 2026-12-10 ejects it as a derivation but keeps it supplied (ND-61). OPEN HINGE.
2. Restoration versus ejection: the October canon restores the rounded value while calling the open form's fractional part open (ND-41, ND-49, ND-23). Today's instruction removes the rounded value. SUPPLIED.
3. Meaning of the fractional part: unknown exact digits (ND-16, ND-06), a variable from measured constants anchored on B_res (ND-04, ND-45), the slice reading (ND-31), a sphere collision point (ND-64), and a flat-universe variable (ND-66). All SUPPLIED.
4. Origin: EM-to-gravity argument (ND-39), simulation endpoint (ND-42, ND-43), and Pioneer charged-particle summation (ND-44) are three accounts. The last is described as the physical path and the simulation as scaffolding. ASSERTED.

## 6. Pre-seal scores

| ID | Sealed prediction | Score | Basis |
|---|---|---|---|
| P1 | No fixed numeric value of A_EGT survives as DERIVED from P1-P6 plus Two Rocks | HIT | ND-35, ND-61, ND-65 |
| P2 | The geometric form does not stand as the non-drift form; quarantined as post-hoc and needs SUPPLIED inputs | HIT | ND-17, ND-18, ND-31, ND-61. It remains only as a supplied candidate |
| P3 | The sim ratio does not stand as an exact form; inexact and a tautology | HIT | ND-09, ND-10, ND-12 |
| P4 | The remaining standing form is the open form, EMPIRICAL INPUT, fractional part unresolved | HIT | Section 1, by elimination |
| P5 | Records attribute the drift to AI-generated code and post-hoc geometric storytelling; git authorship alone does not identify who first wrote the rounded value | PARTIAL | The drift verdicts attach to the derivation paths and the origin scripts (Section 2). The rounded value is called a round or fitting artifact. Authorship clause holds (ND-13, ND-14) |
| P6 | Later records conflict on the geometric form versus the open form; reported, not resolved by a new derivation | HIT | Section 5 item 1 |

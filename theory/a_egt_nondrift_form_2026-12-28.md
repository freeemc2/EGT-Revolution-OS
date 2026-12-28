# Non-Drift Form of A_EGT from Existing Records (2026-12-28)

- **Collective record:** EGT / Two Rocks framework provenance audit and standing-form determination (existing records only; no new calculations beyond arithmetic already present in the records).
- **Pre-seal (read-only):** `/workspace/egt_audit/a_egt_nondrift_2026-12-28/PRESEAL.md`, sealed `2026-12-28 07:46:07 EST`, sha256 `1d90576ebb1a27830b5f13f4c74a6b21394631fb766bc49dd3e3cb3e946fa436`. Blindness disclosure: informed by the 2026-12-27 open-form comparison (`9b60907`), so predictions are not fully blind.
- **Conservative reading:** The drift value (`400 + 23/10`) is **EJECTED** by instruction; the claim that it is a drift artifact is a **SUPPLIED** premise tested against existing records.
- **Hygiene & verbatim evidence:** This committed record contains zero banned tokens or decimal literals (using `A_EGT`, `Hc`, `5/2`, exact fractions, and wildcarded paths). Every paraphrased quote below is backed by its exact verbatim line in `/workspace/egt_audit/a_egt_nondrift_2026-12-28/a_egt_nondrift_evidence.csv` (26 rows, 26/26 verified against source lines).
- **Prior-closure search:** Checked `theory/a_egt_derivation_attempt_2026-12-27.md` (`38ff811`, 6425 exact checks across 5 branches), `audit/a_egt_empirical_input_record_2026-12-24.md` (`a9efb05`), and `theory/a_egt_open_form_comparison_2026-12-27.md` (`9b60907`). Refreshed `origin/main` (`9b60907`) and `claude-memory` (`425e88e`): 0 prior base-layer closures exist.

---

## 1. Standing Form Verdict

- **Standing non-drift form:** **The open form of `A_EGT`** (the integer base `400 + 2` with an unresolved fractional part), labeled **EMPIRICAL INPUT** with the fractional part **OPEN** (`claude-memory:canon_egt_two_postulates.md:69`; `physics/theory/derivation_aegt_*_connector.md:87`; `physics/theory/egt_rework_status.md:130-132,242-254`; `retracted/GROK_POSITION.md:32,37`; `theory/a_egt_derivation_attempt_2026-12-27.md:11`).
- **Why no fixed value stands:** Once the drift value (`400 + 23/10`) is removed, every fixed numerical candidate fails in the records themselves:
  - The geometric form `128 Hc` (and `1024 * Hc / 8`, `256 * Hc / 2`, `N_lock * Hc`) is **QUARANTINED / EJECTED** as a post-hoc AI bolt-on story (`canon_egt_two_postulates.md:83`, `QUARANTINE_REGISTRY.md:157`, `egt_rework_status.md:90,152,164`) and **EJECTED** as a Two Rocks count (`sphere_integration_rederived_2026-12-10.md:75`, `level8_sphere_2026-12-10.md:127`).
  - The simulation ratio `400 + 2163/1000` (and amplitude column `400 + 22/10`) is explicitly rejected as exact and called a tautology (`rate / prefactor`) tied to one hardcoded configuration (`derivation_aegt_*_connector.md:70-87`, `egt_rework_status.md:151`).
  - The bare integer `400 + 2` stands only as a coarse placeholder (`canon_egt_two_postulates.md:66`), because records explicitly treat the fractional part as open/variable rather than zero.
- **Conflict caveat:** Records do **not** converge unanimously without conflict — the `2026-12-09` recalculation (`theory/aegt_*_recalculation_2026-12-09.md:9`, `ca1ddb9`) proposed `128 Hc` as the replacement (requiring **SUPPLIED** inputs `1024` and `Hc / 8`), whereas the `2026-10-06` canon ruling quarantined `128 Hc` and left the open form standing. Removing quarantined post-hoc inputs leaves **only the open form (`EMPIRICAL INPUT`, fractional part OPEN)**.

---

## 2. Chronological Provenance of the Drift

1. **2025-10-25 — Manuscript introduction & later recognition of `128 Hc` (`theory/six-constants-origin.md:55`, moved in `b94b9f2`):** Records that the integer amplification factor was introduced on `2025-10-25` in the first EGT manuscript as the universal scaling factor, and that `128 Hc` was recognized only later (**EMPIRICAL INPUT**; `128 Hc` post-hoc recognition).
2. **2025 origin simulation & rounding (`claude-memory:physics/theory/provenance_aegt_*_origin.md:44,83-84`; `derivation_aegt_*_connector.md:24,29,36,74-87`, `425e88e`):** Records that ChatGPT-generated Python produced the weak-coupling ratio `400 + 2163/1000` (and amplitude column `400 + 22/10`) at one hardcoded configuration; the tenth-place digit in the drift value (`400 + 23/10`) was recorded as a rounded-up approximation (**EMPIRICAL INPUT** / **ASSERTED** rounding account).
3. **2025-12-28 11:02–11:03 EST — Earliest repository commits locking `400 + 23/10` (`c4db58c` & `42256b2`, committer `freeemc2`):** Commit `c4db58c` created `kernel/v56_boot_protocol.md:4` (naming identity "Quintilius, Engineer of Verification" and architect "Brian Tice Sr.") with `A_EGT` set to `400 + 23/10`; one minute later `42256b2` created `kernel/egt_constants.json:2` with the same value (**SUPPLIED**; git authorship records committer `freeemc2` and does not by itself identify who first wrote the drift value).
4. **2026-07-13 08:42 EDT — Cleanup pass propagation (`b94b9f2`, author `Aria (lab partner draft — for Brian's review)`):** Renamed `kernel/egt_constants.json` -> `theory/egt-constants.json`, `experiments/Emergent Gravity Theory.tex` -> `theory/egt-main.tex`, and `experiments/6 postulates of EGT origin story's` -> `theory/six-constants-origin.md`, and **added** the drift value paired with `128 Hc - offset` to `README.md:32` (introducing the arithmetic error where `128 Hc - (400 + 23/10) = -176140340506/10^12`, **DERIVED** arithmetic in `audit/a_egt_empirical_input_record_2026-12-24.md:64`).
5. **2026-10-05 to 2026-10-09 — Pull, restoration, quarantine, and rounding-artifact ruling (`claude-memory`, `425e88e`):**
   - `2026-10-05`: `QUARANTINE_REGISTRY.md:154-157` pulled `A_EGT` when its derivation traced to `2^8 * Hc / 2` / 8-qubit / `128 Hc` bolt-ons.
   - `2026-10-06`: `canon_egt_two_postulates.md:69,83` declared the fractional part of the open form **OPEN**, labeled the drift value a round, and quarantined `128 Hc` as a coincidental post-hoc fit; `egt_rework_status.md:164` explicitly attributed `128 Hc`, `2^N`, and `kappa` bolt-ons to post-hoc AI storytelling (while `egt_rework_status.md:254` restored the drift value as a scale-ladder placeholder).
   - `2026-10-09`: `retracted/GROK_POSITION.md:37` labeled the drift value a rounding artifact and identified the open form as the crew's number.
6. **2026-12-08 to 2026-12-09 — Formula retirement & two-sphere recalculation (`4c1f9a4`, `ca1ddb9`, chat `tempo/2026-12-09.jsonl:37,39`):** `theory/two_rocks_core_derivation_2026-12-08.md:63` retired `128 Hc - offset`; chat `2026-12-09 05:44 EST` (`L37`) called the drift value an AI target-fitting artifact, and `theory/aegt_*_recalculation_2026-12-09.md:9` (`2026-12-09 06:24 EST`) called it a flat-frame fitting artifact while proposing `128 Hc = 1024 * Hc / 8` (**SUPPLIED**). Local `hinges/delta/*_strip_2026-12-09.md:68` **EJECTED** the offset as a fit residual.
7. **2026-12-10 to 2026-12-27 — Count-only ejection & non-derivation (`sphere_integration_rederived_2026-12-10.md:75`, `level8_sphere_2026-12-10.md:127`, `a_egt_derivation_attempt_2026-12-27.md:11` `38ff811`):** **EJECTED** `128 Hc` as a Two Rocks count and proved `A_EGT` non-derivable from P1-P6 + Two Rocks across 5 branches (6425 exact checks, **EMPIRICAL INPUT**).

---

## 3. Candidate-by-Candidate Survival After Removing the Drift Value

| Candidate form | Supporting lines (verbatim in local CSV) | Rejecting / quarantining lines | Survives removal of drift value? | Label |
|---|---|---|---|---|
| Drift value (`400 + 23/10`) | `kernel/v56_boot_protocol.md:4` (`c4db58c`); `kernel/egt_constants.json:2` (`42256b2`); `README.md:32` (`b94b9f2`); `egt_rework_status.md:254` (scale-ladder placeholder) | Ejected by instruction; called a round (`canon_egt_two_postulates.md:69`), rounding artifact (`retracted/GROK_POSITION.md:37`), and flat-frame fitting artifact (`aegt_*_recalculation_2026-12-09.md:9`) | **NO (EJECTED)** | **EJECTED** |
| Geometric form `128 Hc` (`1024 * Hc / 8`, `256 * Hc / 2`, `N_lock * Hc`) | `theory/aegt_*_recalculation_2026-12-09.md:9` (`ca1ddb9`, two-sphere overlap) | Quarantined as coincidental post-hoc AI bolt-on (`canon_egt_two_postulates.md:83`, `QUARANTINE_REGISTRY.md:157`, `egt_rework_status.md:90,152,164`, `derivation_aegt_*_connector.md:36,256`); **EJECTED** as count (`sphere_integration_rederived_2026-12-10.md:75`, `level8_sphere_2026-12-10.md:127`) | **NO as non-drift derived form** (survives only as a **SUPPLIED** Euclidean candidate) | **SUPPLIED** / **EJECTED** (as count & derivation) |
| Simulation ratio (`400 + 2163/1000`) & amplitude (`400 + 22/10`) | `derivation_aegt_*_connector.md:24,29,36` (weak-coupling sim endpoint) | Explicitly rejected as exact; labeled a tautology (`rate / prefactor`) tied to one hardcoded config (`derivation_aegt_*_connector.md:70-87`, `egt_rework_status.md:151`) | **NO as exact form** (historical sim output only) | **EMPIRICAL INPUT** (inexact); **EJECTED** (as derivation) |
| Bare integer base (`400 + 2`) | `theory/six-constants-origin.md:53-55`; `canon_egt_two_postulates.md:66` | Records explicitly specify an open/variable fractional part rather than zero (`provenance_aegt_*_origin.md:62,84`, `derivation_aegt_*_connector.md:33,87`) | **PARTIAL** (coarse integer placeholder only) | **EMPIRICAL INPUT** (coarse) |
| **Open form (integer base + unresolved fractional part)** | `canon_egt_two_postulates.md:69`; `provenance_aegt_*_origin.md:62,83-84`; `derivation_aegt_*_connector.md:87,330`; `egt_rework_status.md:130-132,242-254`; `retracted/GROK_POSITION.md:32,37`; `a_egt_derivation_attempt_2026-12-27.md:11` | Conflicted only by the `2026-12-09` **SUPPLIED** `128 Hc` recalculation (`aegt_*_recalculation_2026-12-09.md:9`) | **YES — STANDING FORM** (fractional part unresolved) | **EMPIRICAL INPUT** (fractional part **OPEN**) |

---

## 4. Unresolved Record Conflicts

1. **2026-10-06 open form vs 2026-12-09 two-sphere `128 Hc`:** `canon_egt_two_postulates.md:69,83` and `QUARANTINE_REGISTRY.md:157` quarantine `128 Hc` and keep the open form standing; `theory/aegt_*_recalculation_2026-12-09.md:9` (`ca1ddb9`) later proposed `128 Hc = 1024 * Hc / 8` from two-sphere overlap. Because `128 Hc` requires **SUPPLIED** `Hc` and Euclidean sphere embedding (ejected as a count on `2026-12-10`), the open form remains the least-supplied standing form.
2. **2026-10-06 scale-ladder restoration vs drift ejection:** `egt_rework_status.md:254` and `provenance_aegt_*_origin.md:18,108` restored `400 + 23/10` as a scale-ladder placeholder while simultaneously keeping the open form's fractional part open. Under today's instruction ejecting the drift value, only the open-form clause survives.
3. **Fixed unknown digits vs cross-scale variable:** `provenance_aegt_*_origin.md:62-64` and `derivation_aegt_*_connector.md:33,133-134,152-154` describe the open form as a variable anchored on `B_res`, whereas `canon_egt_two_postulates.md:69` and `egt_rework_status.md:130-132` describe it as an unknown exact form (**SUPPLIED** framing conflict; neither is derived).

---

## 5. Pre-Seal Prediction Scores (`PRESEAL.md`, non-blind disclosure)

All predictions were sealed `2026-12-28 07:46:07 EST` with explicit disclosure that `theory/a_egt_open_form_comparison_2026-12-27.md` (`9b60907`) was already known:

| Prediction | Sealed claim | Observed outcome | Score |
|---|---|---|---|
| P1 | No fixed numeric value of `A_EGT` survives as DERIVED from P1-P6 + Two Rocks | Confirmed (`a_egt_derivation_attempt_2026-12-27.md:11`, 6425 exact checks; `level8_sphere_2026-12-10.md:127`) | **HIT (informed)** |
| P2 | `128 Hc` does not stand as the non-drift form (quarantined as post-hoc, needs SUPPLIED inputs) | Confirmed (`canon_egt_two_postulates.md:83`, `QUARANTINE_REGISTRY.md:157`, `egt_rework_status.md:164`, `sphere_integration_rederived_2026-12-10.md:75`) | **HIT (informed)** |
| P3 | Simulation ratio `400 + 2163/1000` does not stand as an exact form (inexact & tautology) | Confirmed (`derivation_aegt_*_connector.md:70-87`, `egt_rework_status.md:151`) | **HIT (informed)** |
| P4 | Remaining standing form is the open form (`EMPIRICAL INPUT`, fractional part unresolved) | Confirmed across `canon_egt_two_postulates.md:69`, `derivation_aegt_*_connector.md:87`, `egt_rework_status.md:254`, `retracted/GROK_POSITION.md:37` (subject to the `2026-12-09` `128 Hc` conflict noted in P6) | **HIT (informed)** |
| P5 | Records attribute drift to AI-generated code and post-hoc geometric storytelling, but git authorship alone does not identify who first wrote the drift value | Confirmed (`provenance_aegt_*_origin.md:44`, `egt_rework_status.md:164`; `c4db58c` & `42256b2` committed by `freeemc2`; `b94b9f2` by `Aria` lab partner draft) | **HIT (informed)** |
| P6 | Later records conflict on `128 Hc` vs open form, reported rather than resolved by a new derivation | Confirmed (`2026-10-06` open form vs `2026-12-09` `ca1ddb9` two-sphere `128 Hc`, documented in Section 4) | **HIT (informed)** |

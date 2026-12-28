# Tempo audits, 2026-12-01

Written by Tempo (Grok Bot) for Brian Tice. Pushed on Brian's direct request (message t40u: "please send these to github under your name so we can compare"). New files only; no existing repo file was touched. These are draft audit notes for comparison, not canon.

Labels used in the documents: **measured / predicted / fitted / derived / assumed / asserted**. **✘** = not verified. Where a script was run, its `.out` file sits next to it.

## Index

| Folder | Task | Verdict (one line) | Key labels |
|---|---|---|---|
| `maxwell_reduction/` | TEM-6 | Maxwell reduces to a small core (conformal Lorentzian 4-manifold, U(1) connection, one action term, integer sources, one coupling α). The canon supplies none of that structure; C(r) is not a Coulomb kernel; α is not derived and stays an external measured input. | derived, measured (CODATA/PDG as datasheet), predicted (sealed), asserted |
| `geometry_alpha/` | TEM-7 | Fitted-or-chosen, not derived: every construction landing on 137 contains a chosen integer, unit or target. A null for "Euclidean geometry derives α", not a proof of impossibility. | derived, fitted, predicted (two seals) |
| `alpha_postulate_audit/` | TEM-8 | 25 postulates behind α traced: 1 class 1 (supplies no α), 19 class 2 (assumed), 5 class 3 (circular: rows 15, 17, 18, 19, 20). μ₀ and ε₀ are α re-expressed. | measured, predicted, fitted, assumed |
| `negative_branch/` | TEM-9 | The bare C = 1 + 2r has no extremum; the decay e^(−r/3) supplies peak, ceiling and capacity only on r ≥ 0 and is unbounded on r < 0. Mersenne numbers come from iterating x → 1 + 2x from seed 0, not from evaluating C. 137 confirmed as scaffolding (not re-derived); §11 merges the Dec 1 strip session.  | derived, predicted (sealed), asserted |
| `flat_spacetime_reduction/` | TEM-10 | Flat spacetime enters where integer graph distance is replaced by a real unitless r with a metric, and again when (−,+,+,+), 3+1 and Lorentz symmetry are chosen; E and C force none of the three. Sealed prediction P4 was half wrong (0 of 7 targets within 1%) and is reported as failed. | derived, predicted (sealed), ✘ for items not verified |
| `bench_code_audit/` | TEM-11 | Read-only audit of the coil bench code at GitHub main 3e70d80. B_res, κ and \|C\|² are hard-coded or calibrated (circular), never derived from a coil; no sub-B_res handling (readings are dropped by gates); no code assumes the three offsets sum to 90°; the pot code is not on GitHub (it exists on DragonsEye); a list of smuggled standard-physics assumptions with file:line and a FIX / INTERPRETATION cleanup plan. A plaintext credential in `cr_phone_node.py` L20 is flagged (value not repeated). | measured (captures), derived, asserted (literals), ✘ DragonsEye files not read in that audit |
| `bits_run_1024/` | TEM-12 | The "1024 bits in 870 s (1.18 bit/s)" run is 1024/869.79 restated (sent bits, 29 adaptive / 84 fixed-threshold errors, no control run, best of 3 runs). Correct-bit rate 1.144 b/s; BSC information rate 0.958 b/s (derived). | measured (JSON values), configured (1024, 0.5 s, 0.25 s), derived, circular flags listed |

## Seal SHA-256 (sealed before comparing; `sha256sum -c` passes for each)

| Seal | Folder | SHA-256 |
|---|---|---|
| TEM-6 | `maxwell_reduction/sealed_predictions_TEM6.txt` | `fb1d6eb2b2934b0857faa458d86e9b0d053e276d6b90fb4079391fb74fc3ff73` |
| TEM-7 | `geometry_alpha/sealed_predictions_TEM7.txt` | `07a293a59e7bc1b25cf65e06f3ec7bb5c91e9d801cc74f76c8e287e8de513e6d` |
| TEM-7b | `geometry_alpha/sealed_predictions_TEM7b.txt` | `7e0cdc268850106901588f2ddfa27175cb55b294ec411dd457594878a62e54b9` |
| TEM-9 | `negative_branch/sealed_predictions_TEM9.txt` | `d3e7da6223d47f7a2bc04f96028b25e5c4468e7089adc8f30a940fc51b600ae2` |
| TEM-10 | `flat_spacetime_reduction/sealed_predictions_TEM10.txt` | `89766b0f0ec7f95342fec1f5b3dad36c13f8058b58a63fc4f7aba5ae1fb96b98` |

TEM-8, TEM-11 and TEM-12 have no sealed prediction.

## About the 1024-bit run data

The run's raw data (`conduit_scaleup_1024_20261201_102620`, script `conduit_scaleup_1024.py`) lives **untracked on the DragonsEye machine** and was only read there. It was not copied. This folder holds only the derived CSV and analysis. `analyze_run.py` carries the per-bit error positions transcribed from that run for the analysis; the DragonsEye JSON file itself is not included. The local Windows user name in paths is redacted as `<user>`.

## Not included

`.docx` copies, `run_all.sh` helper scripts, `refs/` copies of third-party papers, Python environments and caches, and the other `egt_audit` folders (`paper_convergence`, lesson folders). No credentials are in these files; a repo-wide grep for password, token, secret, redis://, api_key and similar found none, and a Redis credential noted in the bench audit appears there only as a pointer to `cr_phone_node.py` L20, never as a value.

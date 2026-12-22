# Yang-Mills Asymptotic Decay Record (t144u, 2026-12-22)

Collective EGT / Two Rocks framework record. Local commit only, nothing pushed. This files the Dec 17 audit findings (theory/core_rebuild_open_hinges_2026-12-17.md, commit 8722dec, section 1b) as supplied in t144u. Existing files are untouched.

Source of the record: theory/core_rebuild_open_hinges_2026-12-17.md lines 22-35 (commit 8722dec), cross-checked against code/millennium_problems_Cr.py lines 70-105 and drafts-unpublished/README.md line 13.

## DERIVED (floor, from postulate P4, kernel |C(r)| = (1+2r) e^(−r/3))

- Asymptotic decay rate: limit of ln|C(r)|/r as r grows without bound = −1/3 exactly. Re-checked symbolically: −1/3.
- Unique peak at r_opt = 5/2. d/dr ln|C| = (5 − 2r)/(3(2r + 1)) = 0 has the single root 5/2. The second derivative −4/(2r + 1)^2 is negative everywhere, so |C| decreases monotonically for all r > 5/2.
- Kernel 1/e brackets (re-checked by sign change): the full kernel reaches 1/e of |C(0)| inside (51/4, 103/8); it reaches 1/e of its peak value inside (71/8, 9).

## EJECTED (internal mathematical falsehood)

- "The correlation length xi = 3 is where |C| drops to 1/e" (code/millennium_problems_Cr.py lines 72-78; drafts md lines 58-60). Exact: |C(3)|/|C(0)| = 7/e, which is 7 times 1/e, not 1/e, and still near the peak.
- Correct successors, all closed in 8722dec: xi = 3 is only the 1/e scale of the bare envelope e^(−r/3). The full kernel drops to 1/e of its peak inside (71/8, 9), and to 1/e of |C(0)| inside (51/4, 103/8). "Delta = 1/3" reads correctly only as the envelope rate, not as a 1/e correlation length of the kernel.

## EXTERNAL-POSTULATE-UN-REBUILT (not derived)

- (X1) The Yang-Mills bridge: no compact simple gauge group, four-dimensional Yang-Mills action, or reconstruction step is derived anywhere in the repos. drafts-unpublished/README.md line 13 already records that the bridge from the Yang-Mills action to the C(r) kernel is not derived.
- (X3) "1/3 comes from d = 3 spatial dimensions" (code/millennium_problems_Cr.py line 84): the 1/3 is the supplied P4 exponent; the spatial reading d = 3 is a supplied choice.
- (X2) The conversion Lambda_QCD/3: code/millennium_problems_Cr.py lines 96-105 insert the external value Lambda_QCD = 250 MeV and the assumed lattice spacing a = 1/Lambda_QCD, giving 250/3 MeV (about 83 MeV). The same lines compare against the lattice-QCD lightest glueball range 1500-1700 MeV (midpoint 1600 MeV), and 1600/(250/3) = 96/5, so the result sits about 19 times below that scale.

## Bottom Line

The −1/3 rate is DERIVED. The xi = 3 claim that it is the kernel's 1/e point is EJECTED. The Yang-Mills / mass gap / Lambda_QCD bridge is EXTERNAL-POSTULATE-UN-REBUILT.

## Open Hinges Carried Over (unchanged from 8722dec)

- H1 falloff (tree weight 2^−d versus 1/R), H2 dispersion, H3 hierarchy, H4 scale invariance (P4 versus literal P5), H5 handedness, H6 sign.
- A_EGT, B_res and kappa remain EMPIRICAL INPUT (PEDIGREE) with incomplete derivation pedigrees. r_opt = 5/2 is DERIVED from P4 (8722dec line 48).

## Filing Notes

- No label in the supplied summary changed. Every item matches 8722dec, except the about-19-times glueball comparison, which is not written in 8722dec but is in code/millennium_problems_Cr.py lines 104-105 (ratio 96/5).
- No new calculations beyond re-checking the recorded values above.

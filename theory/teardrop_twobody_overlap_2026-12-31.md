# Two-body nose-to-tail overlap between two teardrop galaxies (2026-12-31)

Pre-seal: local run folder, sealed 2026-12-31 05:36:38 EST, sha256 `b853fdbb3557aa9e2f6e4b982b0c0d89aa8b5bf6447f26f390701d016a516f2f`.
Given frame, stated once: each galaxy is one stretched sphere (nose, taper, tip), a body of revolution with profile rho(u) = a sqrt(1 - u squared) times ((1 - u)/2)^k; nose end rounded, tail tip a point; the only dynamics is the taper-gradient force from the overlap volume between the two bodies, F = -dV_ov/dD.
Setup: A moves nose-first, so A's nose end faces B's trailing tail tip. Separation D is the gap between A's nose end and B's tail tip; negative D means interpenetration, penetration h = -D. Lengths in units of A's nose scale.
Labels: MEASURED, DERIVED, FITTED, EMPIRICAL INPUT. Numbers are rounded values; literal values are in the local findings file.

## Answers

1. Q1, NO (DERIVED). The overlap is bounded by the smaller body. Over spheroid, T1, T2, stretch 1, 2, 4, 8, equal bodies and SPARC mass scale ratios, the largest overlap over A's nose scale cubed is about 34 (equal spheroids, stretch 8); overlap over A's body volume is at most 1; overlap over A's nose part is at most about 27/10 (equal T2). No overlap value lands near the integer reference, the rounded value or the geometric form.
   One cumulative quantity lands on the geometric form: for equal spheroids the integral of the overlap over penetration is 2 Hc a^4 s^2, which at stretch 8 equals 128 Hc a^4. It has units of length to the fourth, equals the geometric form only because stretch 8 was on the grid, and is a coincidence/reference, not validation. Its differences from the integer reference and the rounded value are small and nonzero; the three references are different numbers.
2. Q2 (DERIVED). The overlap is zero for every positive gap, rises from contact with penetration (near-contact powers 2, 3, 4 for spheroid, T1, T2), peaks when the bodies coincide or one is engulfed, and returns to zero after pass-through. It does not grow with separation. The force dV_ov/dh is positive while the overlap grows and negative while it shrinks. The cumulative integral over one contact is finite; a chain of n contacts gives n times one contact only with n as an input.
3. Q3, NO difference in kind (DERIVED). The whole-body force has compact support. A test star feels the other galaxy only while straddling that galaxy's surface: outside overlap fraction 0, inside 1, nonzero derivative only within about one star size of B's tail tip. Same boundary-shell behaviour as the single-body null in `theory/teardrop_galaxy_fullvolume_2026-12-30.md`. No extended force law on the stars.
4. Q4, s is not derivable from mass and speed (DERIVED null). No record ties stretch to mass, speed, Mach number or ram pressure. Frame file line 29: the base selects no shape, s is a free parameter. Missing relation: a rule giving s from mass and speed, or from Mach number and ram pressure.
   Context only, not s (DERIVED from MEASURED): V_flat over redshift value = about 98/100 (NGC 2403), about 45/100 (NGC 2841), about 23/100 (NGC 3198). The three galaxies are not an interacting pair; every pairing is an assumed test configuration.

## Data
SPARC galaxy table lines 143, 145, 152 and bulge table (https://astroweb.cwru.edu/SPARC/); M_bar with Upsilon disk = 1/2, bulge = 7/10 (EMPIRICAL INPUT). NED preferred redshifts via https://ned.ipac.caltech.edu/srs/ObjectLookup?name=<galaxy>: 2202/10^6, 445/10^6, 2118/10^6 (MEASURED). Scale ratios (M_B/M_A)^(1/3): about 65/100, about 151/100, about 232/100 (DERIVED from MEASURED).

## Seal scores
Q1-P1 HIT; Q2-P1 HIT; Q2-P2 HIT; Q3-P1 HIT; Q4-P1 HIT.

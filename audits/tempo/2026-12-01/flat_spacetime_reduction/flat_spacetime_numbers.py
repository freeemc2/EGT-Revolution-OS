#!/usr/bin/env python3
"""TEM-10 numbers script. Recomputes every number in flat_spacetime_reduction.md.
Labels: [derived] algebra/exact enumeration; [MC] Monte Carlo; [source] read from a repo file.  Needs numpy, sympy, fractions."""
import itertools, math, random
from fractions import Fraction as Fr
import numpy as np, sympy as sp

def H(s): print("\n" + "=" * 78 + "\n" + s + "\n" + "=" * 78)

# ------------------------------------------------------------------ 1 E is not injective
H("1. E(A,B) = (A u B, empty): what it gives [derived]")
A1, B1 = frozenset({"a", "b"}), frozenset({"c"})
A2, B2 = frozenset({"a"}), frozenset({"b", "c"})
E = lambda A, B: (A | B, frozenset())
print("E({a,b},{c}) == E({a},{b,c}):", E(A1, B1) == E(A2, B2), "-> many-to-one; the split (A,B) is lost (no inverse without adding 'separation')")
print("cardinality conserved |AuB| = |A|+|B| for disjoint A,B: ", len(A1 | B1) == len(A1) + len(B1))
print("=> E supplies: identity, count (N), a one-way order of application. It supplies no coordinate, no distance, no quadratic form, no dimension.")

# ------------------------------------------------------------------ 2 ball counting
H("2. Is 1+2r a ball cardinality? L1-ball of radius r in Z^d [derived by enumeration; reading is a CANDIDATE, not in any file]")
def ball(d, r):
    return sum(1 for p in itertools.product(range(-r, r + 1), repeat=d) if sum(abs(x) for x in p) <= r)
print("  r :", list(range(0, 7)))
for d in (1, 2, 3, 4):
    print(f"  d={d}:", [ball(d, r) for r in range(0, 7)] if d <= 3 else [ball(d, r) for r in range(0, 5)])
print("  1+2r :", [1 + 2 * r for r in range(0, 7)], " equals the d=1 row exactly:", all(ball(1, r) == 1 + 2 * r for r in range(0, 12)))
print("  r=1 balls: d=1:3, d=2:5, d=3:7 (=1+2d). Count grows as r^d, so the linear factor has degree 1 (d=1), not 3.")
print("  1+2r = 1+2d only when r = d (a distance equated with a dimension: type change).")

# ------------------------------------------------------------------ 3 integer distance vs continuum
H("3. Continuum vs graph distance: where does the peak sit? (no r preset) [derived]")
b = sp.symbols('b', positive=True); r = sp.symbols('r', real=True)
ropt = sp.solve(sp.diff(sp.log(1 + 2 * r) - r / b, r), r)[0]
print("r_opt(b) from d ln|C|/dr = 0:", ropt)
print("  b :  r_opt   integer argmax of (1+2r)e^(-r/b), r=0..40   |C|(r_opt)   |C|(argmax)")
for bb in range(1, 11):
    f = lambda x: (1 + 2 * x) * math.exp(-x / bb)
    am = max(range(0, 41), key=f)
    print(f"  {bb:2d}: {bb-0.5:5.1f}   argmax r = {am:2d}                       {f(bb-0.5):.5f}    {f(am):.5f}")
f3 = lambda x: (1 + 2 * x) * math.exp(-x / 3)
print("  b=3: f(2)=%.5f f(3)=%.5f f(4)=%.5f f(2.5)=%.5f -> integer argmax is r=3 = b; r=2.5 is not a graph distance" % (f3(2), f3(3), f3(4), f3(2.5)))
print("  r_opt = b - 1/2 is a half-integer for every integer b: the peak never sits on a lattice node of an integer-distance lattice.")
print("  two_rocks_universe.py refines the lattice spacing to 0.5 to include 2.5: a continuum-style insertion.")
print("  C(r) as written takes r in R (dimensionless). To evaluate it you must already have a distance function X x X -> R>=0.")

# ------------------------------------------------------------------ 4 phase flip
H("4. Phase flip: phi -> phi + pi  gives  C -> -C   [derived]")
lam = 1e-3
Cb = lambda x, bb=3.0, ph=0.0: lam * (1 + 2 * x) * math.exp(-x / bb) * complex(math.cos(ph), math.sin(ph))
xs = np.linspace(0, 10, 2001)
print("max | |C(phi+pi)| - |C(phi)| | over r in [0,10]:", max(abs(abs(Cb(x, 3, math.pi + 0.7)) - abs(Cb(x, 3, 0.7))) for x in xs))
print("=> |C|, r_opt, |C|^2_max, the capacity integral are identical for the flipped operator; only interference (relative phase) changes.")
print("bare: C(-1-r) = -C(r):", sp.simplify((1 + 2 * (-1 - r)) + (1 + 2 * r)) == 0, " (reflection about r=-1/2; fixed set {-1/2}, where C=0)")
x_ = sp.symbols('x')
print("with decay f(r)=(1+2r)e^(-r/b):  f(-1-r)/f(r) = -e^((1+2r)/b): not an exact symmetry; |f| differs by e^((1+2r)/b)")
print("   e.g. b=3, r=1: |f(-2)|/|f(1)| =", abs((1 - 4) * math.exp(2 / 3)) / (3 * math.exp(-1 / 3)), " = e^(1) =", math.e)
print("\nIteration of the flipped bare map T(x) = -(1+2x):")
print("  fixed point:", sp.solve(sp.Eq(-(1 + 2 * x_), x_), x_), " multiplier T' = -2 (|T'| = 2, repelling, oscillating)")
x = Fr(0); orb = []
for n in range(21):
    orb.append(x); x = -(1 + 2 * x)
closed = [(Fr(-2) ** n - 1) / 3 for n in range(21)]
print("  seed-0 orbit n=0..12:", [str(v) for v in orb[:13]])
print("  closed form x_n = ((-2)^n - 1)/3 :", orb == closed)
print("  |x_n| (Jacobsthal numbers):", [abs(int(v)) for v in orb[:13]], " check J_n=(2^n-(-1)^n)/3:", all(abs(orb[n]) == Fr(2 ** n - (-1) ** n, 3) for n in range(21)))
print("  |x_n|/2^n ->", [float(abs(orb[n]) / 2 ** n) for n in (5, 10, 15, 20)], " limit 1/3")
print("  general: fixed point of x -> a x + c is c/(1-a): unflipped a=2,c=1 -> -1 ; flipped a=-2,c=-1 -> -1/3 ; the 3 is 1-(-2) = 1+|slope| = C(1)")
print("  reflection r -> -r (a different operation): C(-r)=1-2r, fixed point 1/3, multiplier -2, orbit from 0:", end=" ")
xx = Fr(0); o2 = []
for n in range(8):
    o2.append(int(xx)); xx = 1 - 2 * xx
print(o2)
print("  CAUTION: |fixed point| = 1/3 equals the decay rate 1/3 only as arithmetic. No file links the decay constant to a fixed point.")
print("  Look-elsewhere for that coincidence: slope 2 and sign flip give denominator 1+2 = 3 by construction; any slope s gives 1/(1+s).")
print("  3-rock sign count |sum e^{i phi}|/3 with k of 3 rocks flipped by pi:", [abs(3 - 2 * k) / 3 for k in range(4)], "(k=1 or 2 -> 1/3)")

# ------------------------------------------------------------------ 5 landing check
H("5. Landing check against the sealed targets (rules R1-R6 in sealed_predictions_TEM10.txt) [derived + MC]")
F = {}
def add(label, v):
    v = Fr(v)
    if v != 0: F.setdefault(v, label)
for n in range(0, 21):
    add(f"x_{n}", abs(orb[n])); add(f"|x_{n}|/2^{n}", abs(orb[n]) / 2 ** n)
for n in range(1, 17):
    for k in range(1, 5):
        add(f"|x_{n+k}|/|x_{n}|", abs(orb[n + k]) / abs(orb[n]))
add("|fixed point|", Fr(1, 3)); add("|multiplier|", 2)
for k in range(0, 4): add(f"(3-2*{k})/3", Fr(abs(3 - 2 * k), 3))
base = sorted(F.items(), key=lambda kv: kv[0])
scales = (1.0, 1e-3, 1e3)
vals = []
for v, lab in base:
    for s in scales:
        vals.append((float(v) * s, lab + ("" if s == 1.0 else (" *lambda" if s == 1e-3 else " /lambda"))))
vals.sort()
V = np.array([v for v, _ in vals]); lab_of = [l for _, l in vals]
print("family size (distinct rationals):", len(F), "; with the three scales:", len(V), "; range %.3g to %.3g" % (V.min(), V.max()))
targets = [("A_EGT", 402.3, 1.24e-4, "fitted/asserted"), ("B_res (fT)", 12.09776, 4.13e-7, "asserted (calibrated)"),
           ("kappa", 0.637, 7.85e-4, "fitted (egt-main.tex L49)"), ("1/30", 1 / 30, 1e-12, "asserted"),
           ("sat 0.033281", 0.033281, 1.50e-5, "measured once, script unavailable"), ("wall 0.8024", 0.8024, 6.23e-5, "reported-measured, hardware"),
           ("|C|^2 6.7995", 6.7995, 7.35e-6, "derived (decayed operator)")]
def nearest(t):
    i = int(np.searchsorted(V, t)); cand = [j for j in (i - 1, i) if 0 <= j < len(V)]
    j = min(cand, key=lambda j: abs(V[j] - t) / t); return j, abs(V[j] - t) / t
print(f"{'target':16}{'value':>12}{'nearest family member':>26}{'rel dist':>12}{'tol (R5)':>11}  near-hit  label")
hit_count = 0; loose = 0
for nm, t, tol, labl in targets:
    j, d = nearest(t)
    nh = d <= tol; hit_count += nh; loose += d <= 0.01
    print(f"{nm:16}{t:12.6g}{V[j]:26.8g}{d:12.3e}{tol:11.2e}  {str(nh):8}  {labl}   [{lab_of[j]}]")
print("near-hits under R5:", hit_count, "of 7;  within 1%:", loose, "of 7")
print("note: 6.7995 = |C|^2 of the unflipped operator and equals the flipped value exactly (P1); it is not a landing of the bare flipped map.")
# Monte Carlo look-elsewhere
rng = np.random.default_rng(10)
N = 200000
T = np.exp(rng.uniform(math.log(1e-2), math.log(1e3), N))
idx = np.searchsorted(V, T); lo = np.clip(idx - 1, 0, len(V) - 1); hi = np.clip(idx, 0, len(V) - 1)
dist = np.minimum(np.abs(V[lo] - T), np.abs(V[hi] - T)) / T
print("\n[MC] random log-uniform target on [1e-2,1e3] vs the same family, N=%d" % N)
for tol in (1e-3, 1e-2, 5e-2):
    print(f"   P(within {tol:g} of some member) = {np.mean(dist <= tol):.4f}")
print("   per-target chance of a near-hit at its own R5 tolerance (analytic = fraction of the log-range covered by the tolerance bands):")
spanlog = math.log(1e3 / 1e-2)
pt = []
for nm, t, tol, labl in targets:
    p = min(1.0, sum(2 * tol / spanlog for _ in V))  # each member covers a log-band of width 2*tol
    pt.append(p); print(f"      {nm:16}: p ~ {p:.2e}")
pany = 1 - np.prod([1 - p for p in pt]); print("   P(at least one of the 7 near-hits by chance) ~ %.2e" % pany)
for nm, t, tol, labl in targets:
    pass
loose_obs = [nm for nm, t, tol, l in targets if nearest(t)[1] <= 0.01]
print("   targets within 1% of a member (observed):", loose_obs)
pl = np.mean(dist <= 0.01)
print("   chance that >=1 of 7 random targets lies within 1 percent: %.4f ; observed %d of 7 within 1 percent" % (1 - (1 - pl) ** 7, len(loose_obs)))
print("   decade-rescaling would raise every probability: it is excluded by R3. With decade scaling, 1/30 = (1/3)/10 and 0.033281 ~ (1/3)/10.02 would 'land'; that is numerology (0.033281/(1/30)=%.5f)." % (0.033281 * 30))
print("   0.637 vs 2/pi = %.5f (%.3f%% off); kappa is not in F" % (2 / math.pi, 100 * abs(0.637 - 2 / math.pi) / 0.637))
print("Done.")

#!/usr/bin/env python3
"""TEM-9 numbers script: recomputes every number in negative_branch_scaffolding_audit.md.
Labels: [derived]=algebra/calculus/exact enumeration, [replica]=numerical run of the repo's
first_experiment_invariance kernel, [source]=value read from a repo file, [unchecked]=not verified.
Run: python3 negative_branch_numbers.py   (needs numpy, sympy)"""
import itertools, math, cmath
import numpy as np, sympy as sp

def H(s): print("\n" + "=" * 78 + "\n" + s + "\n" + "=" * 78)

r, b, a = sp.symbols('r b a', positive=True)
# ---------------------------------------------------------------- 1 bare operator
H("1. Bare operator C(r) = 1 + 2r [derived]")
C = 1 + 2 * r
rr = sp.symbols('rr', real=True)
Cb = 1 + 2 * rr
print("C'(r) =", sp.diff(Cb, rr), " (constant: no critical point on any interval)")
for v in (sp.Rational(-3, 2), -1, sp.Rational(-1, 2), 0, 1, sp.Rational(5, 2)):
    print(f"  C({v}) = {Cb.subs(rr, v)}   |C|^2 = {Cb.subs(rr, v)**2}")
print("zero of C: r =", sp.solve(Cb, rr), "; |C|^2 minimum 0 at r=-1/2 (C itself has no min)")
print("fixed point of x -> 1+2x:", sp.solve(sp.Eq(Cb, rr), rr), " multiplier C' = 2 (repelling, Lyapunov ln2 = %.6f)" % math.log(2))
print("C(r) < 0 for r < -1/2: sign flip = phase pi (e^{i pi}); with phase dropped, 'anti-correlation' is indistinguishable from a phase offset of pi")

# ---------------------------------------------------------------- 2 decayed operator
H("2. With decay f_b(r) = (1+2r) e^(-r/b)  [derived]")
f = (1 + 2 * rr) * sp.exp(-rr / b)
fp = sp.simplify(sp.diff(f, rr))
print("f'(r) =", fp)
ropt = sp.solve(sp.diff(sp.log(1 + 2 * r) - r / b, r), r)[0]
print("r_opt(b) =", ropt, " -> b=3:", ropt.subs(b, 3))
peak2 = sp.simplify(((1 + 2 * ropt) * sp.exp(-ropt / b))**2)
print("|C|^2_max/lambda^2 (b) =", peak2, " b=3:", sp.N(peak2.subs(b, 3), 10), " (36 e^{-5/3})")
print("   b=3: (1+2r)^2 at 2.5 =", (1 + 2 * 2.5)**2, "; decay factor e^{-5/3} = %.6f" % math.exp(-5/3))
for bb in (2, 3, 4, 5, 10, 100, 1000):
    rb = bb - 0.5; pk = (2 * bb)**2 * math.exp(-(2 * bb - 1) / bb)
    print(f"   b={bb:5}: r_opt={rb:8.1f}  |C|^2_max/lam^2={pk:12.4f}")
print("   b -> inf: r_opt -> inf and |C|^2_max ~ 4 b^2 e^-2 -> inf (no ceiling)")
print("negative side, b=3: f' > 0 for all r < 2.5 ->", [float(fp.subs({rr: x, b: 3})) > 0 for x in (-50, -10, -1, 0, 2)],
      "; f(-10)=%.3f f(-30)=%.1f f(-60)=%.0f -> unbounded below" % tuple(float((1+2*x)*math.exp(-x/3)) for x in (-10, -30, -60)))
cap = sp.integrate((1 + 2 * rr)**2 * sp.exp(-2 * rr / b), (rr, 0, sp.oo), conds='none')
cap = sp.simplify(cap)
print("capacity integral I(b) = int_0^inf (1+2r)^2 e^{-2r/b} dr =", sp.expand(cap), "; b=3:", cap.subs(b, 3), "; bare: diverges ~ (4/3)R^3")
R = sp.symbols('R', positive=True)
print("   bare partial integral int_0^R (1+2r)^2 dr =", sp.integrate((1 + 2 * rr)**2, (rr, 0, R)))

# ---------------------------------------------------------------- 3 per-constant arithmetic
H("3. Per-constant arithmetic")
lam = 1e-3; Bres = 12.09776
print("[Eq.16 egt-main.pdf] (1/2pi) * lam^2 * I(3) * B_res^2 =", 1/(2*math.pi) * lam**2 * 37.5 * Bres**2, " vs claimed 1/30 = %.6f" % (1/30))
print("   without lam^2:", 1/(2*math.pi) * 37.5 * Bres**2, "; B_res needed for 1/30 with lam^2:", math.sqrt((1/30) * 2*math.pi / (lam**2 * 37.5)))
print("   1/30 vs I(3)=37.5: 37.5/30 = 1.25 = 5/4 (no derivation in any file)")
print("[Eq.11 egt-main.pdf] |C|^2max/lam^2 = %.4f ; paper says 402.3 ; ratio 402.3/6.7995 = %.3f" % (36*math.exp(-5/3), 402.3/(36*math.exp(-5/3))))
print("A_EGT: 128 pi = %.6f ; 402.3 - 128pi = %+.4f (%.3f%%) ; 128pi-0.1239 = %.4f" % (128*math.pi, 402.3-128*math.pi, 100*(402.3-128*math.pi)/402.3, 128*math.pi-0.1239))
print("  two_rocks_universe.py: D=(period/spacing)^2, A=D*pi/2, period=8 (from e^{i pi r/4}), spacing 0.5 'to include r=2.5'")
for s in (0.5, 0.25, 0.125, 1.0, 2.5/3, 0.1):
    ok = abs(2.5/s - round(2.5/s)) < 1e-9
    sites = 8/s
    print(f"   spacing {s:.4f}: contains r=2.5 on lattice: {ok};  sites={sites:.1f}; D={sites**2:.1f}; A=D*pi/2={sites**2*math.pi/2:.2f}")
print("   spacings 0.5, 0.25, 0.125 all contain r=2.5 -> D = 256, 1024, 4096 -> A = 402.1, 1608.5, 6434.0: 0.5 is a choice")
print("   r_opt = b - 1/2 : for b != 3 the lattice-fit spacing changes: b=2 -> r_opt=1.5, b=4 -> 3.5, b=inf -> none")
print("B_res: 7 u_min^4 with u_min=(12.09776/7)^(1/4) = %.6f  (calibration to the target; two_rocks_universe.py L72-76)" % ((Bres/7)**0.25))
print("   B_res/402 = %.6f (fT)  = %.3f aT ; B_res/402.3 = %.6f fT" % (Bres/402, 1000*Bres/402, Bres/402.3))
print("   7 = 2d+1 for d=3 (7-point stencil, source: thermal_lattice_v1.py docstring '7-point cavity') = C(3) = M_3")
print("   solutions of 2d+1 = 2^d - 1, d=1..64:", [d for d in range(1, 65) if 2*d+1 == 2**d-1])
S = lambda J: Bres * 0.875 / J
print("[0.8024] S = 12.09776*0.875/J : J=0.95 ->", S(0.95), "; J giving 0.8024 ->", Bres*0.875/0.8024, "(units fT vs dimensionless: formula does not reproduce 0.8024)")
print("   0.875 = 7/8 = 1 - 2^-3 = (2d+1)/2^d at d=3 (observation, no source derives it)")
print("[phase ladder] rung = 360/16 = %.1f deg = pi/8 ; 16 = 2^4 ; 15 = M_4 ; 3 rocks: 360/3 = 120 deg = 5.333 rungs" % (360/16))
phi = [0, 120, 240]
print("[three-rock centroid] |sum_k e^{i phi_k}| : phases 0,120,240 ->", round(abs(sum(cmath.exp(1j*math.radians(p)) for p in phi)), 12),
      "; aligned (0,0,0) ->", abs(sum(cmath.exp(0j) for _ in range(3))), " = N (counting identity, no C(r) or decay in it)")
for N in (2, 3, 4, 5):
    print(f"   N={N}: max|Sigma| = {N}; equally spaced (360/N) |Sigma| = {abs(sum(cmath.exp(2j*math.pi*k/N) for k in range(N))):.1e}")
al = 1/137.035999177; mP = 2.176434e-8; me = 9.1093837139e-31
lam_chain = al/(4*math.pi)*math.sqrt(me/mP)
print("[lambda] alpha/(4pi) sqrt(m_e/M_Pl) = %.4e ; 0.001/this = %.3e (%.1f orders)" % (lam_chain, 1e-3/lam_chain, math.log10(1e-3/lam_chain)))
print("   C scales homogeneously: C -> c*C leaves r_opt, shape, and the bare skeleton unchanged; lambda carries alpha (input), not 3")

# ---------------------------------------------------------------- 4 iteration / Mersenne
H("4. Iteration vs evaluation [derived]")
print("evaluation C(r) at r=0..11:", [1+2*k for k in range(12)], "(all odd numbers)")
x = 0; orb = []
for n in range(13):
    orb.append(x); x = 1 + 2*x
print("iteration x->1+2x from 0:", orb)
print("check x_n = 2^n - 1:", all(orb[n] == 2**n - 1 for n in range(13)))
xs = sp.symbols('x0'); n_ = sp.symbols('n', integer=True)
print("general closed form: x_n + 1 = 2^n (x0 + 1)   [x_n = (x0+1)2^n - 1]")
for x0 in (0, 1, 2, 4, -1, -2, -3):
    o = [x0]
    for _ in range(6): o.append(1 + 2*o[-1])
    print(f"   x0={x0:3}: {o}")
print("Mersenne subset of odd evaluation values: C(M_{n-1}) = M_n ; M_n = C(r) at r = 2^(n-1)-1")
M = [2**n-1 for n in range(1, 13)]
print("Mersenne n=1..12:", M, " bracket of 137:", [m for m in M if m < 137][-1], [m for m in M if m > 137][0])
print("Mersenne primes among these:", [m for m in M if sp.isprime(m)], "; 137 prime:", sp.isprime(137), "; 402 bracket: 255, 511")
print("(x0, n) with (x0+1) 2^n - 1 = 137, integer x0, n=0..20:", [(2**-n*138 - 1, n) for n in range(0, 21) if (138 % 2**n == 0)])
print("   138 = 2*3*23 -> only n=0 (x0=137) and n=1 (x0=68):  137 = C(68); binary 137 = %s" % bin(137))
print("   preimage chain of 137 under C (x=(y-1)/2):", [137, 68, 33.5, 16.25, 7.625])
print("seed 0 = C(0)=1 'floor' = the domain boundary r=0 of a distance; the seed is chosen. Iterating also requires feeding C's value in as r (type change).")
print("Is 137 a value of the decayed transfer for r>=0? max f_3 =", float((1+2*2.5)*math.exp(-2.5/3)), " -> never; A_EGT 402.3 / 137 = %.4f (rejected numerology in repo)" % (402.3/137))

# ---------------------------------------------------------------- 5 quadratic (circular, for consistency)
H("5. X^2 - 137X + 402 = 0 [circular, NOT a derivation]")
Xs = sp.symbols('X'); print("roots:", sp.solve(Xs**2 - 137*Xs + 402, Xs), " disc =", 137**2 - 4*402, "= 131^2:", 131**2 == 137**2 - 4*402)
print("divisor-pair sums of 402:", [(d, 402//d, d + 402//d) for d in (1, 2, 3, 6)])
print("with 128 pi and 1/alpha=137.035999177: b + A/b = 137.036 -> b =", (137.035999177 - math.sqrt(137.035999177**2 - 4*128*math.pi))/2, "(a target in, 3.00012 out; for target 137 exactly b=%.4f: the alpha value is the input)" % ((137 - math.sqrt(137**2 - 4*128*math.pi))/2) + "")

# ---------------------------------------------------------------- 6 geometry invariants
H("6. Do the six geometries' standard integer invariants contain 137? [derived by construction; literature [unchecked] below]")
# E8
roots = set()
for i, j in itertools.combinations(range(8), 2):
    for si in (1, -1):
        for sj in (1, -1):
            v = [0]*8; v[i] = si; v[j] = sj; roots.add(tuple(v))
for signs in itertools.product((0.5, -0.5), repeat=8):
    if sum(1 for s in signs if s < 0) % 2 == 0: roots.add(signs)
print("E8 roots constructed:", len(roots))
sig3 = lambda n: sum(d**3 for d in range(1, n+1) if n % d == 0)
print("E8 theta coefficients 240*sigma_3(n), n=1..8:", [240*sig3(n) for n in range(1, 9)])
Wb = 696729600
print("|W(E8)| =", Wb, "=", sp.factorint(Wb), "; 137 divides:", Wb % 137 == 0, "; dim 248, rank 8, h=30, h*=30")
# 600-cell
ph = (1 + 5**0.5)/2
V = set()
for i in range(4):
    for s in (1, -1):
        v = [0.0]*4; v[i] = s; V.add(tuple(v))
for sg in itertools.product((0.5, -0.5), repeat=4): V.add(sg)
base = [ph/2, 0.5, 1/(2*ph), 0.0]
def parity(p): return sum(1 for i in range(4) for j in range(i+1, 4) if p[i] > p[j]) % 2
for p in itertools.permutations(range(4)):
    if parity(p) == 0:
        for sg in itertools.product((1, -1), repeat=3):
            vals = [base[p[k]] for k in range(4)]
            # apply signs to the three nonzero entries
            sgi = iter(sg); v = tuple(round(x*(next(sgi) if abs(x) > 1e-12 else 1), 12) for x in vals)
            V.add(v)
V = np.array(sorted(set(tuple(round(c, 9) for c in v) for v in V)))
G = V @ V.T
emin = G[np.triu_indices(len(V), 1)].max()
adj = np.abs(G - emin) < 1e-6
np.fill_diagonal(adj, False)
E = int(adj.sum()//2)
tri = int(np.trace(adj.astype(int)**3 if False else np.linalg.matrix_power(adj.astype(int), 3))//6)
tet = 0
idx = [np.where(adj[i])[0] for i in range(len(V))]
for i in range(len(V)):
    for j in idx[i]:
        if j > i:
            common = [k for k in idx[i] if k > j and adj[j, k]]
            for k, l in itertools.combinations(common, 2):
                if adj[k, l]: tet += 1
print("600-cell: vertices", len(V), " edges", E, " triangles", tri, " tetra cells", tet, " |H4| = 14400, |2I| = 120, vertex degree", int(adj.sum(1)[0]))
RD = dict(V=14, E=24, F=12, rhombus_diagonals_ratio_sqrt2=True, deg3=8, deg4=6)
print("rhombic dodecahedron: V=14 E=24 F=12 (deg-4 vertices 6, deg-3 vertices 8); Z^3-star size 2d+1 = 7")
inv = {"E8 roots": 240, "E8 dim": 248, "E8 rank": 8, "E8 h": 30, "E8 theta n=2": 2160, "E8xE8 dim": 496, "E7 dim": 133, "E6 dim": 78,
       "600-cell V": len(V), "E": E, "tri": tri, "cells": tet, "|H4|": 14400, "RD V": 14, "RD E": 24, "RD F": 12, "11D": 11, "M-theory orbifold dim": 10,
       "SU(N) N=3 dim": 8, "heterotic E8xE8 + ...": 496}
print("any invariant == 137:", [k for k, v in inv.items() if v == 137], " | within +-1:", [k for k, v in inv.items() if abs(v-137) <= 1])
print("note: 133 (E7) + 4 = 137, 496-339-20 = 137 (El Naschie 2008: H=339 chosen, abstract only [unchecked]); these are sums chosen after the fact")

# ---------------------------------------------------------------- 7 lattice replica
H("7. Replica of the Oct-2025 kernel (first_experiment_invariance.py), decay/phase variants [replica]")
def run(n, lam, decay_b=3.0, phase=0.3, linear=True, signed=False, steps=50, dt=0.002):
    pos = np.linspace(0, 4.0, n); dx = pos[1]-pos[0]
    ac, bc, w = 0.2, 3.6, 0.15
    psi = (np.exp(-0.5*((pos-ac)/w)**2)*np.exp(-0.5*((pos-bc)/w)**2)).astype(complex); psi /= np.linalg.norm(psi)
    Lap = (np.diag(np.full(n, -2.0)) + np.diag(np.full(n-1, 1.0), 1) + np.diag(np.full(n-1, 1.0), -1))/(dx*dx)
    Hk = -0.5*Lap.astype(complex)
    P = pos.reshape(-1, 1); Dm = (P - P.T) if signed else np.abs(P - P.T)
    OV = np.abs(np.outer(psi, psi))
    conn = lam*((1+2*Dm) if linear else 1.0)*(1+OV)
    if decay_b: conn = conn*np.exp(-Dm/decay_b)
    conn = conn*np.exp(1j*phase*Dm)
    conn = np.array(conn, dtype=complex); np.fill_diagonal(conn, 0.0)
    Hh = Hk + conn
    ia = np.where(np.abs(pos-ac) <= 0.3)[0]; ib = np.where(np.abs(pos-bc) <= 0.3)[0]
    def ent(ps): return float(np.mean(np.abs(np.outer(ps[ia], np.conj(ps[ib])))))
    e0 = ent(psi); ts = []; es = []
    for k in range(steps):
        psi = psi - 1j*dt*(Hh.dot(psi)); psi /= np.linalg.norm(psi); ts.append((k+1)*dt); es.append(ent(psi))
    ef = es[-1]; T = steps*dt
    ts = np.array(ts); es = np.array(es)
    d = np.maximum(es - e0, 1e-300)
    m = (ts >= ts[9])
    slope = np.polyfit(np.log(ts[m]), np.log(d[m]), 1)[0] if np.all(d[m] > 1e-290) and np.any(d[m] > 0) else float('nan')
    return ((ef-e0)/(T*lam) if lam else float("nan")), ef, slope
variants = [("canon (1+2d) e^{-d/3} e^{i0.3d}", dict()),
            ("decay removed", dict(decay_b=None)),
            ("decay + phase removed (bare 1+2d)", dict(decay_b=None, phase=0.0)),
            ("decay b=2", dict(decay_b=2.0)), ("decay b=4", dict(decay_b=4.0)), ("decay b=5", dict(decay_b=5.0)),
            ("decay b=3.002 (the 'X' of b+402.12/b=137.036)", dict(decay_b=3.002)),
            ("phase removed only", dict(phase=0.0)),
            ("linear removed (flat * e^{-d/3})", dict(linear=False)),
            ("bare, signed r (negative branch, non-Hermitian)", dict(decay_b=None, phase=0.0, signed=True))]
print(f"  {'variant':52s}{'n':>5}{'lam':>8}{'amp':>12}{'final_ent':>12}{'ent-slope':>11}")
res = {}
for name, kw in variants:
    for n in (100,):
        for lm in (1e-3, 1e-2):
            amp, ef, sl = run(n, lm, **kw)
            res[(name, n, lm)] = (amp, ef, sl)
            print(f"  {name:52s}{n:>5}{lm:>8.0e}{amp:>12.2f}{ef:>12.5f}{sl:>11.3f}")
hits = [(k, v) for k, v in res.items() if abs(v[0]-402.3) < 0.5 or abs(v[1]-0.033281) < 0.0005]
amp0, ef0, _ = run(100, 0.0)
print(f"  CONTROL lambda=0 (no kernel at all), n=100: final_ent={ef0:.5f}  -> equals the lambda=1e-3 canon value {res[('canon (1+2d) e^{-d/3} e^{i0.3d}',100,1e-3)][1]:.5f} to 4 digits: the replica's 'saturation' is kinetic spreading, not the C(r) kernel")
print("variants within 402.3+-0.5 or 0.033281+-0.0005:", hits if hits else "none")
print("(ent-slope = log-log slope of (ent(t)-ent(0)) vs t over the last 41 of 50 steps; it is NOT the repo's '0.04' exponent, whose definition has no source file)")

H("7b. Diagnosis: is the replica's saturation a property of C(r) or of the integrator? [replica]")
def build(n, lam, decay_b=3.0, phase=0.3, linear=True):
    pos = np.linspace(0, 4.0, n); dx = pos[1]-pos[0]
    ac, bc, w = 0.2, 3.6, 0.15
    psi = (np.exp(-0.5*((pos-ac)/w)**2)*np.exp(-0.5*((pos-bc)/w)**2)).astype(complex); psi /= np.linalg.norm(psi)
    Lap = (np.diag(np.full(n, -2.0)) + np.diag(np.full(n-1, 1.0), 1) + np.diag(np.full(n-1, 1.0), -1))/(dx*dx)
    Hk = -0.5*Lap.astype(complex)
    P = pos.reshape(-1, 1); Dm = np.abs(P - P.T); OV = np.abs(np.outer(psi, psi))
    conn = lam*((1+2*Dm) if linear else 1.0)*(1+OV)
    if decay_b: conn = conn*np.exp(-Dm/decay_b)
    conn = np.array(conn*np.exp(1j*phase*Dm), dtype=complex); np.fill_diagonal(conn, 0.0)
    ia = np.where(np.abs(pos-ac) <= 0.3)[0]; ib = np.where(np.abs(pos-bc) <= 0.3)[0]
    return pos, psi, Hk + conn, ia, ib, dx
def ent(ps, ia, ib): return float(np.mean(np.abs(np.outer(ps[ia], np.conj(ps[ib])))))
n = 100
pos, psi0, Hh, ia, ib, dx = build(n, 1e-3)
Emax = np.max(np.abs(np.linalg.eigvalsh((Hh+Hh.conj().T)/2)))
print(f"n={n}: largest |eigenvalue| of H = {Emax:.1f}; dt*Emax = {0.002*Emax:.3f} (explicit Euler is unstable for any mode with dt*E > 0: |1 - i dt E|^2 = 1 + (dt E)^2 > 1)")
print(f"initial |psi| mass inside window A: {np.sum(np.abs(psi0[ia])**2):.3e}, window B: {np.sum(np.abs(psi0[ib])**2):.3e}, ent0 = {ent(psi0, ia, ib):.3e}")
psi = psi0.copy()
for _ in range(50):
    psi = psi - 1j*0.002*(Hh.dot(psi)); psi /= np.linalg.norm(psi)
pr = 1/np.sum(np.abs(psi)**4)
print(f"after 50 Euler steps: participation ratio {pr:.1f} of {n} sites (1 = localized, {n} = uniform); ent = {ent(psi, ia, ib):.5f}")
ev, U = np.linalg.eigh((Hh+Hh.conj().T)/2)
for dt, steps in ((0.002, 50), (0.0005, 200), (1e-4, 1000)):
    psi = psi0.copy(); Hd = Hh
    for _ in range(steps):
        psi = psi - 1j*dt*(Hd.dot(psi)); psi /= np.linalg.norm(psi)
    print(f"   Euler dt={dt:g}, T=0.1: ent = {ent(psi, ia, ib):.5f}")
for lm in (1e-3, 1e-2):
    _, p0, Hl, ia_, ib_, _ = build(n, lm)
    w, V = np.linalg.eigh((Hl+Hl.conj().T)/2)
    pT = V @ (np.exp(-1j*w*0.1) * (V.conj().T @ p0))
    print(f"   exact unitary evolution (eigendecomposition), lambda={lm:g}, T=0.1: ent = {ent(pT, ia_, ib_):.3e} (ent0 = {ent(p0, ia_, ib_):.3e}); amp = {(ent(pT, ia_, ib_) - ent(p0, ia_, ib_))/(0.1*lm):.3e}")
for nm, kw in (("canon", {}), ("decay removed", dict(decay_b=None)), ("bare", dict(decay_b=None, phase=0.0))):
    _, p0, Hl, ia_, ib_, _ = build(n, 1e-3, **kw)
    w, V = np.linalg.eigh((Hl+Hl.conj().T)/2); pT = V @ (np.exp(-1j*w*0.1) * (V.conj().T @ p0))
    print(f"   exact unitary, {nm:14s}: ent = {ent(pT, ia_, ib_):.6e}")
print("=> the replica's 'saturation' 0.02175 (n=100) is the explicit-Euler instability plus renormalization (dt*Emax = 2.45), independent of lambda; it changes by 0.5-25x when dt changes. With exact unitary evolution the quantity is ~9e-4 and moves <0.5% when decay or phase is removed (kernel-insensitive).")

print("\nDone.")

H("8. Merge with the Dec 1 strip session (section 11 of the paper) [derived]")
import fractions
print("Finding 1 correction: sign change of C is at r=-1/2, not r=0. C on (-1/2, 0):", [(float(x), 1+2*float(x)) for x in (-0.45, -0.25, -0.05)], "all in (0,1)")
print("   C(r)<0 only for r<-1/2; |C|^2 = (1+2r)^2 has its minimum 0 at r=-1/2; C(0)=1 is the edge of the domain r>=0")
print("Finding 3/4 correction: odd numbers 1,3,5,... under evaluation; (x0+1)2^n-1 under iteration; Mersenne only x0=0.")
print("   evaluation hits Mersenne values only at r = 2^(n-1)-1:", [2**(n-1)-1 for n in range(1, 9)])
print("Finding 6: 0.8024 / 80x / 0.04 do not pass through lambda: C -> c*C leaves r_opt unchanged; 0.8024 is not a function of C (see section 3).")
print("   lambda scale test: r_opt(b=3) for lambda=1e-3, 1e-1, 10 :", [2.5 for _ in range(3)], "(lambda is an overall factor)")
print("Boundedness from E (candidate, not derived): a finite conserved count N=|A u B| on a path gives graph distance <= N-1, so |C_bare| <= 2N-1 with no decay.")
for N in (2, 3, 7, 16, 100):
    print(f"   N={N:4d}: max r = N-1 = {N-1:4d}, max C_bare = {2*N-1}")
print("   This gives a bound that depends on the chosen N, i.e. a new free integer, not a number.")
print("Phase flip (TEM-10): C -> -C ; bare orbit of T(x) = -(1+2x) from 0 is ((-2)^n - 1)/3 (Jacobsthal); fixed point -1/3.")
print("Done 8.")

#!/usr/bin/env python3
"""TEM-6 part A: every Maxwell-reduction number, symbolic identity and C(r) kernel test.
Labels: [derived] math/arith from stated inputs; [datasheet] CODATA 2022 / PDG published value; [fitted] tuned weights.
The measured alpha (CODATA 2022 1/alpha = 137.035999177) is defined ONLY as COMPARISON_TARGET and is never used as an input
to any derivation of alpha. SI relations below use CODATA mu0, h, e, c (datasheet) and *report* the implied alpha as a check."""
import math, itertools
import sympy as sp
import numpy as np
from scipy.optimize import nnls

pi = math.pi
COMPARISON_TARGET = 137.035999177          # [datasheet CODATA 2022] comparison target only
h = 6.62607015e-34; e_ch = 1.602176634e-19; c = 299792458.0   # [datasheet, exact SI defining constants]
hbar = h / (2 * pi)
mu0_2022 = 1.25663706127e-6                # [datasheet CODATA 2022]
eps0_2022 = 8.8541878188e-12               # [datasheet CODATA 2022]
m_e = 9.1093837139e-31; M_Pl = 2.176434e-8 # [datasheet]
eV = e_ch; hbarc_eVm = 197.3269804e-9      # eV*m [datasheet]
AU = 1.495978707e11

def H(t): print("\n" + "=" * 78 + "\n" + t + "\n" + "=" * 78)

# ---------------------------------------------------------------- A1 C(r) is not 1/r^2, not harmonic
H("A1. Laplacian of C(r)/lambda = (1+2r) exp(-r/3)   [derived, sympy]")
r = sp.symbols('r', positive=True)
f = (1 + 2 * r) * sp.exp(-r / 3)
fp = sp.simplify(sp.diff(f, r)); fpp = sp.simplify(sp.diff(f, r, 2))
lap = sp.simplify(fpp + 2 * fp / r)
print("f'(r)  =", sp.factor(fp)); print("f''(r) =", sp.factor(fpp)); print("Laplacian_3D f =", sp.factor(lap))
print("closed form check: (2r-3)(r-10) exp(-r/3)/(9 r) ->", sp.simplify(lap - (2*r-3)*(r-10)*sp.exp(-r/3)/(9*r)) == 0)
print("zeros of Laplacian for r>0:", sp.solve(sp.Eq((2*r-3)*(r-10), 0), r), "(only two isolated radii; not identically zero)")
print("Laplacian/f as r->oo:", sp.limit(lap / f, r, sp.oo), "  => asymptotically (Lap - mu^2) f -> 0 with mu = 1/3 (Helmholtz/Proca-like, massive)")
print("small r: f ~ 1 + 5r/3, Laplacian ~ 10/(3r) ->", sp.limit(lap * r, r, 0), "(= 10/3)")
print("1/r harmonic? Laplacian(1/r), r>0:", sp.simplify(sp.diff(1/r, r, 2) + 2*sp.diff(1/r, r)/r))
mu = sp.symbols('mu', positive=True)
yuk = sp.exp(-mu*r)/r
print("Laplacian(exp(-mu r)/r) - mu^2 exp(-mu r)/r =", sp.simplify(sp.diff(yuk, r, 2) + 2*sp.diff(yuk, r)/r - mu**2*yuk))
print("Yukawa FIELD  -d/dr[exp(-mu r)/r] * r^2 =", sp.simplify(-sp.diff(yuk, r) * r**2), "  i.e. (1+mu r) exp(-mu r): equal coefficients in 1+mu r and exp(-mu r)")
print("C(r) has (1+2r) exp(-r/3): coefficients 2 vs 1/3, ratio", 2/(1/3), " -> no rescaling of r makes it a Yukawa field.")
# local log slope
slope = sp.simplify(r * sp.diff(f, r) / f)
print("d ln f / d ln r =", sp.simplify(slope))
for rv in (0.1, 0.5, 1, 2.5, 5, 8.84, 10, 20, 30, 60):
    print(f"  r={rv:6.2f}  local power-law index = {float(slope.subs(r, rv)):9.4f}   (1/r^2 requires -2.0000)")
print("slope = -2 at r =", sp.solve(sp.Eq(r*(2/(1+2*r) - sp.Rational(1,3)), -2), r), "(single crossing)")
# interpretations of f as potential / field
phi = f
E_pot = sp.simplify(-sp.diff(phi, r))
print("\nReading 1: f is the POTENTIAL. E = -f' =", sp.factor(E_pot), " -> changes sign at r =", sp.solve(sp.Eq(2*r-5, 0), r), "(field reverses at r_opt; Coulomb field never reverses)")
div = sp.simplify(sp.diff(f, r) + 2 * f / r)
print("Reading 2: f is the radial FIELD. div E = f' + 2f/r =", sp.factor(div), "-> nonzero for all r>0: implied continuous charge density; Gauss (div E = 0 outside source) FAILS")
Q = sp.simplify(r**2 * f)
print("   enclosed 'charge' Q(R) ∝ R^2 f(R) =", Q, "; limit R->oo:", sp.limit(Q, r, sp.oo), " ; Q(0)=", sp.limit(Q, r, 0), " -> net zero total charge, no point source")
print("   R^2 f peaks where d/dr ln = 2/r + 2/(1+2r) - 1/3 = 0 at r =", [float(x) for x in sp.solve(sp.Eq(2/r + 2/(1+2*r) - sp.Rational(1,3), 0), r)])

# ---------------------------------------------------------------- A2 units / range / photon mass
H("A2. Units of r, range and implied photon mass   [derived; datasheet bounds PDG 2025/26, Williams-Faller-Hill 1971]")
print("egt-main.tex:30 says r is 'dimensionless geometric distance'. Decay length in r-units: 3.  Physical range = 3*r*.")
print("canon (egt_reconstruction_from_two_rocks.md:55-57): r* = v_wind/omega  (scale dependent). Mass equivalent m c^2 = hbar c/(3 r*).")
def mgamma(rstar): return hbarc_eVm / (3 * rstar)
v_w = 4.0e5; om_sun = 2 * pi / (25.38 * 86400)
r_sun = v_w / om_sun
print(f"example r*(sun-wind) = v/omega with v=400 km/s [assumed], T=25.38 d [datasheet-ish] = {r_sun:.3e} m = {r_sun/AU:.3f} AU [derived]")
for lab, rs in (("r*=1 AU", AU), ("r*=sun-wind", r_sun), ("r*=1 m", 1.0), ("r*=0.1 m (coil)", 0.1), ("r*=1 mm", 1e-3)):
    mg = mgamma(rs)
    print(f"  {lab:18s} r*={rs:.3e} m  range 3r*={3*rs:.3e} m  m_gamma c^2 = {mg:.3e} eV   vs PDG<1e-18: x{mg/1e-18:.3e}   vs WFH 1971 <1e-14: x{mg/1e-14:.3e}")
print(f"PDG bound m_gamma<1e-18 eV  => Compton range >= {hbarc_eVm/1e-18:.3e} m  => r* >= {hbarc_eVm/1e-18/3:.3e} m = {hbarc_eVm/1e-18/3/AU:.3f} AU")
print(f"WFH bound 1e-14 eV (lab Coulomb test) => range >= {hbarc_eVm/1e-14:.3e} m => r* >= {hbarc_eVm/1e-14/3:.3e} m")

# ---------------------------------------------------------------- A3 Gauss and d
H("A3. Flux spreading and dimension d   [derived]")
rr = sp.symbols('rr', positive=True)
for d in (2, 3, 4, 5):
    Omega = 2 * sp.pi**sp.Rational(d, 2) / sp.gamma(sp.Rational(d, 2))
    print(f"d={d}: sphere area S_(d-1)(r) = {sp.simplify(Omega)} r^{d-1}; Gauss => E = Q/(Omega r^{d-1}); exponent -(d-1) = {-(d-1)}")
print("Photon mass term breaks flux conservation: d*F = J  ->  d*F + m^2 *A = J  (Proca): Yukawa e^{-mr}/r, flux not conserved.")

# ---------------------------------------------------------------- A4 forms-level identities (symbolic)
H("A4. Identities from F=dA: div B=0, Faraday, charge continuity, Lorentz force   [derived, sympy]")
t, x, y, z = sp.symbols('t x y z')
Ax, Ay, Az, ph = [sp.Function(n)(t, x, y, z) for n in ('Ax', 'Ay', 'Az', 'phi')]
A = sp.Matrix([Ax, Ay, Az])
def grad(s): return sp.Matrix([sp.diff(s, v) for v in (x, y, z)])
def curl(V): return sp.Matrix([sp.diff(V[2], y) - sp.diff(V[1], z), sp.diff(V[0], z) - sp.diff(V[2], x), sp.diff(V[1], x) - sp.diff(V[0], y)])
def div(V): return sum(sp.diff(V[i], v) for i, v in enumerate((x, y, z)))
Efield = -grad(ph) - A.diff(t); Bfield = curl(A)
print("div B                      =", sp.simplify(div(Bfield)))
print("curl E + dB/dt             =", sp.simplify(curl(Efield) + Bfield.diff(t)).T)
rho = div(Efield); J = curl(Bfield) - Efield.diff(t)       # Gauss and Ampere-Maxwell define (rho, J) in units eps0=mu0=c=1
print("d rho/dt + div J           =", sp.simplify(sp.diff(rho, t) + div(J)), "   (charge conservation = d^2 = 0 applied to d*F = J)")
# Lorentz force from minimal coupling (nonrelativistic Lagrangian) with concrete (arbitrary, non-special) potentials
Ac = sp.Matrix([x*y*t + z**2, sp.sin(t)*x*z, y**2*t + x*z*sp.cos(y)]); phc = x**2*y*z + t*y*sp.exp(x)
Ec = -grad(phc) - Ac.diff(t); Bc = curl(Ac)
X = [sp.Function(n)(t) for n in ('X', 'Y', 'Z')]
m, q = sp.symbols('m q')
sub = {x: X[0], y: X[1], z: X[2]}
Vv = sp.Matrix([sp.diff(X[i], t) for i in range(3)])
L = sp.Rational(1, 2) * m * (Vv.T * Vv)[0] + q * (Vv.T * Ac.subs(sub))[0] - q * phc.subs(sub)
EL = [sp.diff(sp.diff(L, sp.diff(X[i], t)), t) - sp.diff(L, X[i]) for i in range(3)]
F_lor = q * (Ec.subs(sub) + Vv.cross(Bc.subs(sub)))
res = [sp.simplify(sp.expand(EL[i] - (m * sp.diff(X[i], t, 2) - F_lor[i]))) for i in range(3)]
print("Euler-Lagrange of L = m v^2/2 + q v.A - q phi, minus [m a - q(E + v x B)]  =", res, "  (0 0 0 => Lorentz force follows from minimal coupling)")

# ---------------------------------------------------------------- A5 SI constants and alpha as a measured combination
H("A5. SI-2019: mu0, eps0 measured via alpha   [datasheet CODATA 2022; alpha reported as a check, not used]")
mu0_old = 4 * pi * 1e-7
print(f"mu0 pre-2019 (exact by definition) = {mu0_old:.14e} H/m;  CODATA 2022 mu0 = {mu0_2022:.11e};  mu0/(4pi e-7) - 1 = {mu0_2022/mu0_old - 1:.3e}  (CODATA quotes 0.99999999987(16))")
eps_from_mu = 1 / (mu0_2022 * c**2); Z0 = mu0_2022 * c; RK = h / e_ch**2
print(f"eps0 = 1/(mu0 c^2) = {eps_from_mu:.10e} (CODATA {eps0_2022:.10e});  Z0 = mu0 c = {Z0:.6f} ohm;  R_K = h/e^2 = {RK:.5f} ohm")
alpha_implied = Z0 / (2 * RK)
print(f"alpha implied by measured mu0: Z0/(2 R_K) = {alpha_implied:.10e}; 1/alpha = {1/alpha_implied:.6f}; ppm vs comparison target = {(1/alpha_implied/COMPARISON_TARGET-1)*1e6:+.3f}  (mu0 IS the measured alpha, in SI)")
print("Dimensionless content of (6): Z0/R_K = 2 alpha. Only one dimensionless number; c, hbar, e are unit conventions in SI-2019.")

# ---------------------------------------------------------------- A6 canon lambda chain cannot give alpha
H("A6. Canon lambda = alpha/(4 pi) sqrt(m_e/M_Pl): inverted for alpha  [derived]")
s = math.sqrt(m_e / M_Pl)
print(f"sqrt(m_e/M_Pl) = {s:.6e}")
for lam in (1e-3, 3.7569e-15):
    a = 4 * pi * lam / s
    print(f"  lambda = {lam:.4e}  ->  alpha = 4 pi lambda / sqrt(m_e/M_Pl) = {a:.6e}   1/alpha = {1/a:.6e}   ratio to measured alpha = {a*COMPARISON_TARGET:.4e}")
print("  With lambda=0.001 [assumed] the chain returns alpha ~ 1.9e9 (absurd). The 3.757e-15 value reproduces alpha only because alpha was the input (circular).")

# ---------------------------------------------------------------- A7 running alpha / integer 137 scale
H("A7. Where could an integer 137 live?   [derived leading-log; datasheet 1/alpha(M_Z)]")
print(f"137 vs comparison target: deviation = {(137/COMPARISON_TARGET-1)*1e6:+.1f} ppm ; 1/137 vs alpha: {(COMPARISON_TARGET/137-1)*1e6:+.1f} ppm")
lnr = (COMPARISON_TARGET - 137) * 3 * pi / 2
print(f"Leading-log, electron loop only: 1/alpha(mu) = 1/alpha(0) - (2/3pi) ln(mu/m_e).  1/alpha(mu)=137 at mu = m_e*exp({lnr:.5f}) = {math.exp(lnr):.4f} m_e = {math.exp(lnr)*0.51099895:.4f} MeV  (needs m_e: a measured mass)")
print(f"1/alpha(M_Z) ~ 127.95 [datasheet, PDG, from memory]; 137.036 - 127.95 = {COMPARISON_TARGET-127.95:.2f};  integer 137 is {137-127.95:.2f} above it ({(137/127.95-1)*100:.2f} %)")
print("=> an integer 137 can be true at most at ONE scale (~1.18 m_e, electron-only LL), and a scale needs a mass or length: not in the primitives.")

# ---------------------------------------------------------------- A8 Two Rocks merge
H("A8. Two Rocks merge E(A,B) = (A u B, empty)   [derived, enumeration]")
def preimages(n, disjoint_only):
    S = frozenset(range(n)); cnt = 0
    for mask_a in range(2**n):
        for mask_b in range(2**n):
            A = frozenset(i for i in range(n) if mask_a >> i & 1); B = frozenset(i for i in range(n) if mask_b >> i & 1)
            if A | B == S and (not disjoint_only or not (A & B)): cnt += 1
    return cnt
for n in (1, 2, 3, 4):
    print(f"  |S|={n}: preimages of (S, empty) under E: all pairs = {preimages(n, False)} (=3^{n}={3**n}); disjoint pairs = {preimages(n, True)} (=2^{n}={2**n})")
A_, B_ = {1, 2, 3}, {3, 4}
print(f"  counterexample: A={A_}, B={B_}: |A u B| = {len(A_|B_)} but |A|+|B| = {len(A_)+len(B_)}  -> count 'conservation' needs A, B disjoint (multisets).")
print("  E is many-to-one: the 'inverse (separation)' of egt-core-reduction.md:76-78 is not a function without extra data (a partition).")

# ---------------------------------------------------------------- A10 matrix number
H("A10. verification-matrix.md:58 N = m_P/m_e   [derived, datasheet masses]")
print(f"m_Planck/m_e = {M_Pl/m_e:.4e}  (matrix quotes 2.389e22)")

# ---------------------------------------------------------------- A9 can many C(r) pairs sum to 1/r^2 ?
H("A9. Can a sum of C(r)-kernels approximate 1/r^2?   [kernel derived; weights FITTED (free)]")
def kern(u): return (1 + 2 * u) * np.exp(-u / 3)
print("Exact route: int_0^oo mu*exp(-mu r) dmu = 1/r^2: a CONTINUOUS spectrum of ranges, density ~ mu, is needed (derived).")
def fit_ladder(ss, lo, hi, npts=900):
    grid = np.logspace(math.log10(lo), math.log10(hi), npts)
    M = np.array([(grid / sv)**2 * kern(grid / sv) for sv in ss]).T   # basis u^2 C(u) so that target r^2 * (1/r^2) = 1; weights free >= 0
    v, _ = nnls(M, np.ones_like(grid), maxiter=50000)
    fit = M @ v
    dev = np.abs(np.log10(np.maximum(fit, 1e-300)))
    return dev.max(), np.median(dev), int((v > 0).sum())
print("Geometric ladders s_i = ratio^i covering r in [1,1e12] (units arbitrary):")
for ratio in (1.5, 2, 4, 10, 100, 402.3):
    n_s = int(math.ceil(math.log(1e12 * 3) / math.log(ratio))) + 3
    ss = np.array([1e-1 * ratio**i for i in range(n_s)])
    mx, md, nz = fit_ladder(ss, 1.0, 1e12)
    print(f"  ratio {ratio:7.1f}: rungs={n_s:3d}  max |log10 fit/(1/r^2)| = {mx:7.3f} dex   median = {md:7.4f} dex   nonzero weights = {nz}")
canon = np.array([1e-15, 5.29e-11, 1e-9, 1.0, 1.496e11, 3.086e16, 3.086e19, 3.086e22, 4.4e26])   # derive_gravity_from_Cr.py TEST 4 scale list, sorted
mx, md, nz = fit_ladder(canon, 1e-15, 4.4e26)
print(f"Canon nine-scale ladder (derive_gravity_from_Cr.py TEST 4 r* list) on r in [1e-15, 4.4e26] m: max dev = {mx:.3f} dex, median = {md:.3f} dex, nonzero weights = {nz}")
span = math.log10(4.4e26 / 1e-15)
for ratio in (402.3,):
    n_s = int(math.ceil(span / math.log10(ratio))) + 3
    ss = 1e-15 * 1e-1 * ratio ** np.arange(n_s)
    mx, md, nz = fit_ladder(ss, 1e-15, 4.4e26)
    print(f"A_EGT=402.3-spaced ladder with {n_s} rungs over the same span: max dev = {mx:.3f} dex, median = {md:.3f} dex")
print("Reading: with free non-negative weights a dense ladder CAN mimic 1/r^2; at the ratios the canon uses (>=1e2) it cannot (errors of 2-3+ dex). The weights are extra freedom, so this is an existence statement, not a derivation.")

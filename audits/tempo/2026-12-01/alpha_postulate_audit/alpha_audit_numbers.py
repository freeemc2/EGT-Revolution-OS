#!/usr/bin/env python3
"""TEM-8: recompute every number quoted in audit_checklist.md. Labels: [derived] arithmetic from stated inputs; inputs are tagged
[datasheet] (CODATA 2022 / PDG 2026 / BIPM, read this session), [measured] (published experiment, read), [claim] (repo text).
Nothing here derives alpha; the measured value is used only as the thing being audited."""
from fractions import Fraction as Fr
import mpmath as mp, sympy as sp
mp.mp.dps = 30
def H(t): print("\n" + "=" * 78 + "\n" + t + "\n" + "=" * 78)
h = mp.mpf("6.62607015e-34"); e = mp.mpf("1.602176634e-19"); c = mp.mpf(299792458)      # [datasheet] SI 2019 exact (BIPM brochure)
hbar = h / (2 * mp.pi)
a_inv_codata = mp.mpf("137.035999177"); a_codata = 1 / a_inv_codata                       # [datasheet] CODATA 2022 (NIST page)
sig_codata = mp.mpf("0.000000021")

H("1. l_EGT = sqrt(hbar c / (A_EGT B_res)) as written in proposals/egt_auger_hadronic_scale.tex l.43-50   [derived]")
B = mp.mpf("12.09776e-15")                                  # [claim] T
for nm, A in (("A = 2^8 pi/2 = 402.1239 (the draft's own value)", 2**8 * mp.pi / 2), ("A = 402.3 (egt-constants.json)", mp.mpf("402.3"))):
    val = mp.sqrt(hbar * c / (A * B))
    print(f"  {nm}: sqrt(hbar c/(A B)) = {mp.nstr(val,9)}  (numeric only; see units below)")
# units as exponent vectors over (kg, m, s, A)
U = {"hbar": (1, 2, -1, 0), "c": (0, 1, -1, 0), "B(T)": (1, 0, -2, -1), "e": (0, 0, 1, 1)}
hc = tuple(a + b for a, b in zip(U["hbar"], U["c"])); q = tuple(a - b for a, b in zip(hc, U["B(T)"]))
print("  units of hbar*c/B (kg,m,s,A exponents):", q, "-> m^3 A ; sqrt ->", tuple(Fr(x, 2) for x in q), "= m^(3/2) A^(1/2)  NOT a length")
lmag = mp.sqrt(hbar / (e * (2 * mp.pi / 2 * 2**7) * B))
print(f"  dimensionally valid magnetic length sqrt(hbar/(e A B)), A=2^8 pi/2: {mp.nstr(lmag,9)} m (units: sqrt(J s /(C T)) = m)")
lP = mp.mpf("1.616255e-35")                                 # [datasheet] Planck length (CODATA 2018/2022 value, quoted from memory: verify)
print(f"  '700 l_P' = {mp.nstr(700*lP,6)} m  (claimed l_EGT = 1.15e-20 m; ratio 1.15e-20/l_P = {mp.nstr(mp.mpf('1.15e-20')/lP,6)})")
print(f"  hbar c / 1.15e-20 m = {mp.nstr(hbar*c/mp.mpf('1.15e-20')/e/mp.mpf(10)**12,6)} TeV (the 17.2 TeV used in the g-2 hunt)")

H("2. kappa, 402.3, 128 pi, B_res bridge   [derived]")
C2 = 36 * mp.e**(-mp.mpf(5) / 3)
print(f"  |C|^2 at r=2.5 = 36 exp(-5/3) = {mp.nstr(C2,10)}")
print(f"  2/pi = {mp.nstr(2/mp.pi,10)} ; kappa(claim)=0.6370 -> +{mp.nstr((mp.mpf('0.637')/(2/mp.pi)-1)*100,3)} % above 2/pi")
print(f"  T^2 needed for A=402.3 with kappa=0.637: {mp.nstr(mp.mpf('402.3')/(C2*mp.mpf('0.637')),8)} ; (8 pi)^2/|C|^2 = {mp.nstr((8*mp.pi)**2/C2,8)}; with kappa=2/pi and T=8pi/|C|: |C|^2 T^2 kappa = {mp.nstr(C2*(8*mp.pi)**2/C2*2/mp.pi,10)} = 128 pi = {mp.nstr(128*mp.pi,10)}")
print(f"  five A values: 402, 402.163, 402.2, 402.3, 128 pi = {mp.nstr(128*mp.pi,8)}; 128 pi - 0.1239 = {mp.nstr(128*mp.pi-mp.mpf('0.1239'),8)} (README l.32 says this equals 402.3: it equals 402.000); 402.3-128 pi = {mp.nstr(mp.mpf('402.3')-128*mp.pi,5)}")
print(f"  B_res/lambda = 12.09776 fT/0.001 = {mp.nstr(mp.mpf('12.09776')/mp.mpf('0.001'),8)} pT (pure division); B_res/402 = {mp.nstr(mp.mpf('12.09776')/402,8)} fT = {mp.nstr(mp.mpf('12.09776')/402*1000,6)} aT  (egt-main.pdf eq.3 prints '30.094 fT': factor 1000 unit slip)")
K2 = mp.mpf("4.2745e10"); nuCs = mp.mpf("9192631770")     # [claim, cm/physics/theory/derivation_aegt_402_connector.md] Hz/T^2
dy = K2 * (B)**2 / nuCs
print(f"  quadratic Zeeman at B_res: K2 B^2/nu_Cs = {mp.nstr(dy,4)} (claim needed 3.68e-14: gap {mp.nstr(mp.mpf('3.68e-14')/dy,3)}x)")
print("  two_rocks_universe.py: u_min=(12.09776/7)^(1/4) =", mp.nstr((mp.mpf('12.09776')/7)**mp.mpf('0.25'),8), "; 7 u_min^4 =", mp.nstr(7*((mp.mpf('12.09776')/7)**mp.mpf('0.25'))**4,8), "(calibration to the target: the 'lattice refinement constant' result is true by construction, since u(r=a)=a*u_min/a=u_min for every a)")

H("3. Quadratic X^2 - 137 X + 402 = 0   [derived]")
X = sp.symbols("X"); print("  roots:", sp.solve(X**2 - 137 * X + 402, X), "; 402 = 3*134, 3+134 = 137; divisor-pair sums of 402:", [(d, 402 // d, d + 402 // d) for d in (1, 2, 3, 6)])
for T in (3, 7, 50, mp.mpf("137.035999177")):
    T = sp.nsimplify(T) if not isinstance(T, mp.mpf) else sp.Float(str(T), 20)
    print(f"  target T={T}: X^2 - (T+402/T) X + 402 has roots", [sp.N(r, 12) for r in sp.solve(X**2 - (T + 402 / T) * X + 402, X)], "-> T is always a root")

H("4. Wyler (formula as given on MathWorld; original paper not read)   [derived arithmetic]")
aw = (9 / (8 * mp.pi**4)) * (mp.pi**5 / (2**4 * mp.factorial(5)))**(mp.mpf(1) / 4)
print(f"  alpha_W = (9/8pi^4)(pi^5/(2^4 5!))^(1/4): 1/alpha_W = {mp.nstr(1/aw,12)} ; minus CODATA = {mp.nstr(1/aw-a_inv_codata,6)} ; {mp.nstr((1/aw/a_inv_codata-1)*1e6,4)} ppm ; {mp.nstr((1/aw-a_inv_codata)/sig_codata,6)} sigma_CODATA")

H("5. SI 2019 and mu0 = 2 alpha h/(e^2 c)   [derived from datasheet inputs]")
mu0 = 2 * a_codata * h / (e**2 * c); eps0 = 1 / (mu0 * c**2); Z0 = mu0 * c
print(f"  mu0 = {mp.nstr(mu0,12)} N/A^2 (NIST CODATA 2022: 1.25663706127(20)e-6); eps0 = {mp.nstr(eps0,12)} F/m; Z0 = {mp.nstr(Z0,10)} ohm")
print(f"  mu0/(4pi e-7) - 1 = {mp.nstr(mu0/(4*mp.pi*mp.mpf('1e-7'))-1,5)}  (no longer exactly 1); u_r(mu0)=u_r(alpha)={mp.nstr(sig_codata/a_inv_codata,3)}")
print(f"  inverting: alpha from mu0 = {mp.nstr(1/(mu0*e**2*c/(2*h)),15)}^-1 -> returns the input alpha exactly: mu0 is alpha re-expressed")

H("6. Recoil route and tensions   [derived from published values; Parker/Morel/PDG/Fan as read]")
Rb = (mp.mpf("137.035999206"), mp.mpf("0.000000011")); Cs = (mp.mpf("137.035999046"), mp.mpf("0.000000027")); ae = (mp.mpf("137.035999166"), mp.mpf("0.000000015"))
def ns(x, y): return (x[0] - y[0]) / mp.sqrt(x[1]**2 + y[1]**2)
print(f"  Rb - Cs = {mp.nstr(Rb[0]-Cs[0],4)} ({mp.nstr((Rb[0]-Cs[0])/Rb[0]*1e9,4)} ppb), {mp.nstr(ns(Rb,Cs),4)} sigma (papers/PDG: 5.5 sigma)")
print(f"  a_e route - Rb = {mp.nstr(ae[0]-Rb[0],3)}: {mp.nstr(ns(ae,Rb),3)} sigma (Fan: 2.1) ; a_e - Cs: {mp.nstr(ns(ae,Cs),3)} sigma (Fan: 3.9)")
print(f"  CODATA 2022 value minus each: a_e {mp.nstr((a_inv_codata-ae[0]),3)}, Rb {mp.nstr(a_inv_codata-Rb[0],3)}, Cs {mp.nstr(a_inv_codata-Cs[0],3)} ; it sits between the three (a combination, PDG 10.3.1)")
print(f"  Parker 2018 Table 1: listed corrections sum -4.58 ppb vs final 0.20 ppb total uncertainty -> {mp.nstr(4.58/0.20,3)}x the final uncertainty (0.16 stat, 0.12 syst)")
print(f"  sensitivity: alpha^2 = (2 Rinf/c)(m_At/m_e)(h/m_At) => d alpha/alpha = 1/2 d(h/m)/(h/m) + 1/2 dRinf/Rinf + 1/2 d(m_At/m_e)/(m_At/m_e); Parker: Rinf 0.006 ppb, mass ratio < 0.1 ppb")

H("7. a_e series: size of each term and the inversion   [derived arithmetic; coefficients as read]")
al = a_codata; x = al / mp.pi
C4 = mp.mpf(197) / 144 + mp.pi**2 / 12 - mp.pi**2 * mp.log(2) / 2 + 3 * mp.zeta(3) / 4
print(f"  C4 closed form 197/144 + pi^2/12 - (pi^2/2) ln2 + 3 zeta(3)/4 = {mp.nstr(C4,15)}  vs Aoyama 2012 Eq.5: -0.328478965579193  (diff {mp.nstr(C4-mp.mpf('-0.328478965579193'),3)})   [formula from memory, verified numerically]")
coef = {1: mp.mpf("0.5"), 2: C4, 3: mp.mpf("1.181241456"), 4: mp.mpf("-1.9097"), 5: mp.mpf("6.08")}    # C8: Aoyama 2012 abstract; C10: CODATA 2022 A1^(10)
tot = 0
for n, cn in coef.items():
    t = cn * x**n; tot += t; print(f"  n={n} (order alpha^{n}): C = {mp.nstr(cn,10):>14}  term = {mp.nstr(t,6):>14}")
print(f"  sum of mass-independent QED terms = {mp.nstr(tot,14)} ; a_e (Fan 2023 measured) = 1.15965218059e-3 ; residual = {mp.nstr(mp.mpf('1.15965218059e-3')-tot,4)} (to be supplied by mass-dependent + hadronic + electroweak terms; not evaluated here)")
print(f"  10th-order term {mp.nstr(coef[5]*x**5,3)} vs Fan total uncertainty 1.3e-13: C10 matters at the size of the measurement error")
print(f"  d alpha/alpha ~= d a_e/a_e: 1.3e-13/1.15965e-3 = {mp.nstr(mp.mpf('1.3e-13')/mp.mpf('1.15965218059e-3'),3)} (Fan quotes 0.11 ppb in alpha)")

H("8. running alpha   [derived arithmetic from PDG 2026 values]")
print(f"  1/alpha(0) = 137.035999 ; 1/alpha_hat(MZ) = 127.930(8) ; ratio = {mp.nstr(mp.mpf('137.035999177')/mp.mpf('127.930'),6)} ; Delta alpha_had^(5)(MZ) = 0.02783(6)")

H("9. CODATA LSA bookkeeping   [from CODATA 2022 text read]")
print("  133 input data, 79 adjusted constants, nu = 54; chi^2 = 109.6 before expansion factors (prob 0.001 %); factors 1.7 on H data (Tables 11,12,14) and 2.5 on D1-D6 (Table 25; which data these are: not checked); final chi^2 = 44.2 (prob 83 %).")

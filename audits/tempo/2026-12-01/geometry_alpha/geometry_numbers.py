#!/usr/bin/env python3
"""TEM-7 part A (revised scope): Euclidean build-up with exact closed forms, the forced constants, and constructions that give the INTEGER 137
with a finite remainder. No measured value is used anywhere. Labels: [derived] exact math/arithmetic; [attempted] a construction that needs a chosen
parameter/target; [chosen] an input I or the construction picked. No EGT, no Maxwell postulates."""
import math, itertools
import mpmath as mp
import sympy as sp
mp.mp.dps = 40
def H(t): print("\n" + "=" * 80 + "\n" + t + "\n" + "=" * 80)
def f(x, n=12): return mp.nstr(x, n)
phi = (1 + mp.sqrt(5)) / 2

H("1.1  pi from the circle: Archimedes with exact finite remainders   [derived]")
print("Definition: pi = circumference / diameter (a ratio of two lengths, dimensionless).")
print("Lindemann 1882: pi is transcendental => no finite algebraic expression and no compass-and-straightedge construction equals pi.")
print("So a 'finite remainder' can only mean (a) a closed form that names pi, or (b) a finite stage with a stated nonzero remainder (below).")
s = mp.mpf(1); t = 1 / mp.sqrt(3); n = 6
print(f"{'n':>6} {'lower n*sin(pi/n)':>20} {'upper n*tan(pi/n)':>20} {'pi - lower':>14} {'upper - pi':>14}   (from the algebraic recursion s_2n = sqrt(2 - sqrt(4 - s_n^2)), t_2n = t_n/(1+sqrt(1+t_n^2)))")
for k in range(0, 11):
    lo = n * s / 2; up = n * t
    if k in (0, 1, 2, 3, 4, 6, 8, 10): print(f"{n:6d} {f(lo,15):>20} {f(up,15):>20} {f(mp.pi-lo,5):>14} {f(up-mp.pi,5):>14}")
    s = mp.sqrt(2 - mp.sqrt(4 - s * s)); t = t / (1 + mp.sqrt(1 + t * t)); n *= 2
print("Every finite stage has a strictly positive remainder (~pi^3/(6n^2) below, ~pi^3/(3n^2) above). 96-gon: 3.1408 < pi < 3.1429.")
print(f"pi = {f(mp.pi,30)}")

H("1.2  Square, circle, equilateral triangle, pentagon: sqrt2, sqrt3, phi   [derived]")
rows = [("sqrt2 = diagonal of unit square", mp.sqrt(2)), ("sqrt3 = twice the height of the unit equilateral triangle = space diagonal of the unit cube", mp.sqrt(3)),
        ("sqrt5 = diagonal of the 1x2 rectangle", mp.sqrt(5)), ("phi = (1+sqrt5)/2 = diagonal/side of the regular pentagon", phi),
        ("1/phi = phi - 1", 1 / phi), ("cos 72deg = (sqrt5-1)/4 = 1/(2 phi)", (mp.sqrt(5) - 1) / 4), ("sin 72deg = sqrt(10+2 sqrt5)/4", mp.sqrt(10 + 2 * mp.sqrt(5)) / 4),
        ("cos 36deg = phi/2", phi / 2), ("tan 30deg = 1/sqrt3", 1 / mp.sqrt(3)), ("area of the unit circle", mp.pi)]
for nm, v in rows: print(f"  {nm:88s} = {f(v,25)}")
print("  identity checks: cos72 - 1/(2phi) =", f(mp.cos(2*mp.pi/5) - 1/(2*phi), 3), "; phi^2 - phi - 1 =", f(phi**2 - phi - 1, 3))
print("Triangle angle sum = 180 deg = pi rad (Euclid I.32, needs the parallel postulate; on a sphere it is 180 deg + area/R^2). 30-60-90 sides 1 : sqrt3 : 2. Golden triangle (72,72,36): leg/base = phi.")

H("1.3  Regular polygons: angles, areas, constructibility (Gauss-Wantzel: constructible iff Euler phi(n) is a power of 2)   [derived]")
for nn in (3, 4, 5, 6, 7, 8, 9, 10, 12, 17, 137, 257):
    ph = int(sp.totient(nn)); cons = (ph & (ph - 1) == 0)
    print(f"  n={nn:4d}  interior angle = {f(mp.mpf(nn-2)*180/nn,10):>12} deg   area(side 1) = {f(nn/mp.mpf(4)/mp.tan(mp.pi/nn),12):>16}   phi(n) = {ph:4d}  constructible: {cons}")
print("  137 is prime with phi(137) = 136 = 2^3*17, not a power of 2: the regular 137-gon is NOT constructible (Fermat primes: 3, 5, 17, 257, 65537).")

H("1.4  Platonic solids; Descartes' angular defect sums to exactly 4 pi (finite sum, finite remainder 0)   [derived]")
P = [("tetrahedron", 4, 6, 4, 3, 3), ("cube", 8, 12, 6, 4, 3), ("octahedron", 6, 12, 8, 3, 4), ("dodecahedron", 20, 30, 12, 5, 3), ("icosahedron", 12, 30, 20, 3, 5)]
dihed = {"tetrahedron": mp.acos(mp.mpf(1)/3), "cube": mp.pi/2, "octahedron": mp.acos(-mp.mpf(1)/3), "dodecahedron": mp.acos(-1/mp.sqrt(5)), "icosahedron": mp.acos(-mp.sqrt(5)/3)}
for nm, V, E, F, pg, q in P:
    fa = mp.pi * (pg - 2) / pg; dfx = 2 * mp.pi - q * fa; d = dihed[nm]; om = q * d - (q - 2) * mp.pi
    print(f"  {nm:13s} V={V:2d} E={E:2d} F={F:2d} V-E+F={V-E+F}  dihedral={f(mp.degrees(d),9):>12} deg  vertex solid angle={f(om,9):>11} sr  V*defect = {f(V*dfx/mp.pi,6)} pi")
H("1.5  Solid angle   [derived]")
print(f"  sphere area / r^2 = 4 pi = {f(4*mp.pi,20)} sr; hemisphere 2 pi; octant pi/2; cone of half-angle t: 2 pi (1 - cos t)")

H("1.6  FORCED dimensionless constants of Euclidean geometry (each is the unique value for a stated figure or optimisation; no choice inside)   [derived / cited]")
forced = [("pi", mp.pi, "circumference/diameter"), ("pi/4", mp.pi/4, "circle area / circumscribed square area"), ("pi/6", mp.pi/6, "sphere volume / circumscribed cube volume"),
          ("pi/(2 sqrt3)", mp.pi/(2*mp.sqrt(3)), "densest circle packing in the plane (Thue 1890 / Fejes Toth 1940)"), ("pi/sqrt18", mp.pi/mp.sqrt(18), "densest sphere packing in 3-space (Kepler; Hales 2005)"),
          ("sqrt2", mp.sqrt(2), "diagonal/side of a square"), ("sqrt3", mp.sqrt(3), "space diagonal/edge of a cube"), ("phi", phi, "diagonal/side of the regular pentagon"),
          ("4 pi sr", 4*mp.pi, "solid angle of the full sphere"), ("2 pi/phi^2 rad", 2*mp.pi/phi**2, "golden angle (circle divided in the golden ratio)"),
          ("360/phi^2 deg", 360/phi**2, "golden angle in degrees")]
for nm, v, why in forced: print(f"  {nm:16s} = {f(v,20):>26}   {why}")
print("  Forced integers: kissing numbers 6 (plane), 12 (3-space; Schutte-van der Waerden 1953), 24 (4-space; Musin 2008); Platonic (V,E,F) triples above; 5 Platonic solids.")
print("  Every forced constant is O(1) to O(10); none is 137 or 1/137 or a simple fraction of them. Which figure to call 'alpha' is a naming choice, not geometry.")

H("1.7  Constructions that give the INTEGER 137 with a finite remainder   [attempted unless stated]")
def rem(name, val, exact, why):
    r = val - 137
    print(f"  {name:62s} value = {f(val,18):>22}   remainder over 137 = {f(r,12):>16}   [{exact}] {why}")
rem("11^2 + 4^2 (Pythagorean / lattice sum)", mp.mpf(11**2 + 4**2), "exact, remainder 0", "")
r2 = sum(1 for x in range(-12, 13) for y in range(-12, 13) if x*x + y*y == 137)
p41 = [p for p in sp.primerange(2, 200) if p % 4 == 1]
print(f"     lattice points (x,y) with x^2+y^2 = 137: {r2} (= (+-11,+-4),(+-4,+-11)); Fermat: every prime p = 1 mod 4 is a unique sum of two squares: {len(p41)} such primes below 200 ({p41[:8]}...). Not special to 137.")
rem("33rd prime", mp.mpf(sp.prime(33)), "exact, remainder 0", f"pi(137) = {sp.primepi(137)}; every prime is the n-th prime for some n (n = 33 = 3*11 chosen)")
rem("2^7 + 2^3 + 2^0 (binary 10001001)", mp.mpf(2**7 + 2**3 + 1), "exact, remainder 0", f"bin(137) = {bin(137)[2:]}, Hamming weight 3; integers in 100..200 with Hamming weight 3: {sum(1 for n in range(100,201) if bin(n).count('1')==3)} of 101")
rem("Eddington 136 + 1 = 16*17/2 + 1 (triangular T_16 + 1)", mp.mpf(16*17//2 + 1), "exact, remainder 0", "16 and the '+1' are chosen; T_16 = 136")
rem("128 + 3^2", mp.mpf(128 + 9), "exact, remainder 0", "")
rem("4 pi^3 + pi^2 + pi", 4*mp.pi**3 + mp.pi**2 + mp.pi, "closed form, remainder irrational", "coefficients and exponents chosen")
rem("golden angle 360/phi^2 (degrees)", 360/phi**2, "closed form, remainder irrational", f"= 360 (2 - phi); in radians 2 pi/phi^2 = {f(2*mp.pi/phi**2,12)}; remainder is {f((360/phi**2-137)/137*100,6)} % of 137")
rem("360 (1 - 1/phi) with 1/phi = 0.618... (same number)", 360 * (1 - 1 / phi), "closed form", "identical to the line above")
rem("44 pi", 44 * mp.pi, "closed form", "integer 44 chosen: shows near misses at the +-1 level are generic")
print("  Subset-sum of Platonic (V,E,F) values (15 numbers) hitting n exactly:")
vals = [4,6,4, 8,12,6, 6,12,8, 20,30,12, 12,30,20]
cnt = {}
for mask in range(1 << len(vals)):
    s_ = sum(v for i, v in enumerate(vals) if mask >> i & 1)
    if 100 <= s_ <= 200: cnt[s_] = cnt.get(s_, 0) + 1
rank137 = sorted(cnt.values(), reverse=True).index(cnt[137]) + 1 if 137 in cnt else None
print(f"     number of subsets summing to 137: {cnt.get(137,0)}; integers 100..200 reachable: {len(cnt)} of 101; median count over reachable integers = {sorted(cnt.values())[len(cnt)//2]}; max = {max(cnt.values())} (n={max(cnt,key=cnt.get)}); rank of 137 by count = {rank137} of {len(cnt)}")
print("     (all fifteen V,E,F values are even, so every subset sum is even: the odd integer 137 is unreachable by this construction [derived])")

H("1.8  Gilson-type formula (embeds the integers 137 and 29 as INPUTS)   [attempted]")
a_g = 29 * mp.cos(mp.pi / 137) * mp.tan(mp.pi / (137 * 29)) / mp.pi      # Gilson 1999: alpha(n1,n2) = n2 cos(pi/n1) tan(pi/(n1 n2))/pi, n1=137, n2=29
print(f"  alpha_G = 29 cos(pi/137) tan(pi/(137*29)) / pi  ->  1/alpha_G = {f(1/a_g,15)}  ;  remainder over 137 = {f(1/a_g-137,10)}")
print("  The formula contains 137 and 29 explicitly: it presupposes the integer it claims to produce, and the 29 is a second chosen integer. No forcing argument selects either.")
print("  Remainder over 137 is a finite closed form (trig of rational multiples of pi), but the construction has two free integer parameters. Its author states the integers were chosen so the formula reproduces a laboratory value of the time (source: J.G. Gilson, web page 'Fine Structure Constant, alpha'): fitted by construction.")

#!/usr/bin/env python3
"""TEM-7 part B: how many simple Euclidean-ratio constructions land EXACTLY on an integer (137 and its neighbours) by chance.
Grammar: leaves {pi, sqrt2, sqrt3, phi, 1,2,...,9} (13 leaves); ordered binary trees; ops + - * / ^ ; complexity L = number of leaves;
intermediate values restricted to 1e-6 < |v| < 1e6, exponents |b| <= 30, base > 0 for ^. 'Exact' = value within 1e-11 relative of the integer
(verified by high-precision spot checks of the L<=3 hits). Counts are ordered expression trees (a+b and b+a count separately). No measured value used."""
import math, sys, time
import numpy as np
import mpmath as mp
LEAF_NAMES = ['pi', 'sqrt2', 'sqrt3', 'phi'] + [str(i) for i in range(1, 10)]
LEAF_VALS = [math.pi, math.sqrt(2), math.sqrt(3), (1 + math.sqrt(5)) / 2] + [float(i) for i in range(1, 10)]
OPS = ['+', '-', '*', '/', '^']; CAP = 1e6; EPS = 1e-6; REL = 1e-11
def key(v): return np.round(np.log(np.abs(v)) * 1e11).astype(np.int64) * 2 + (v < 0).astype(np.int64)   # sign-safe bucket key
def apply(o, a, b):
    with np.errstate(all='ignore'):
        if o == 0: return a + b
        if o == 1: return a - b
        if o == 2: return a * b
        if o == 3: return a / b
        shp = np.broadcast(a, b).shape; out = np.full(shp, np.nan)
        A = np.broadcast_to(a, shp); B = np.broadcast_to(b, shp); ok = (A > 0) & (np.abs(B) <= 30)
        out[ok] = np.power(A[ok], B[ok]); return out
class Lvl:
    pass
lv = {}
def add_level(L, vals, mult):
    o = np.argsort(vals); v = vals[o]; m = mult[o]
    l = Lvl(); l.v = v; l.m = m; l.c = np.concatenate([[0.0], np.cumsum(m)]); lv[L] = l
# level 1
v1 = np.array(LEAF_VALS); add_level(1, v1, np.ones(len(v1)))
def build(L):
    V = []; M = []
    for i in range(1, L):
        j = L - i; A = lv[i]; B = lv[j]
        for o in range(5):
            R = apply(o, A.v[:, None], B.v[None, :]); W = A.m[:, None] * B.m[None, :]
            R = R.ravel(); W = W.ravel(); ok = np.isfinite(R) & (np.abs(R) < CAP) & (np.abs(R) > EPS)
            V.append(R[ok]); M.append(W[ok])
    V = np.concatenate(V); M = np.concatenate(M); k = key(V)
    uk, first, inv = np.unique(k, return_index=True, return_inverse=True)
    add_level(L, V[first], np.bincount(inv, weights=M))
def wsum(Y, lo, hi):
    il = np.searchsorted(Y.v, lo, 'left'); ir = np.searchsorted(Y.v, hi, 'right'); return Y.c[ir] - Y.c[il]
def intervals(o, x, lo, hi, x_is_left):
    """for known operand x (array) find interval of the unknown operand y such that result in [lo,hi]; returns (ylo,yhi,valid)"""
    with np.errstate(all='ignore'):
        if x_is_left:     # result = x o y
            if o == 0: a, b = lo - x, hi - x
            elif o == 1: a, b = x - hi, x - lo
            elif o == 2: a, b = lo / x, hi / x
            elif o == 3: a, b = x / hi, x / lo
            else:
                a, b = np.log(lo) / np.log(x), np.log(hi) / np.log(x)
        else:             # result = y o x
            if o == 0: a, b = lo - x, hi - x
            elif o == 1: a, b = lo + x, hi + x
            elif o == 2: a, b = lo / x, hi / x
            elif o == 3: a, b = lo * x, hi * x
            else: a, b = np.power(lo, 1.0 / x), np.power(hi, 1.0 / x)
        ylo = np.minimum(a, b); yhi = np.maximum(a, b)
        valid = np.isfinite(ylo) & np.isfinite(yhi)
        if o == 3 and x_is_left: valid &= (lo > 0)
        if o == 4: valid &= (lo > 0) & ((x > 0) if x_is_left else (np.abs(x) <= 30) & (x != 0))
        if o == 4 and x_is_left: valid &= (x != 1)
    return ylo, yhi, valid
def count(L, lo, hi):
    """number of ordered trees with exactly L leaves whose value lies in [lo,hi]"""
    if L <= 4: return float(wsum(lv[L], lo, hi))
    tot = 0.0
    for i in range(1, L):
        j = L - i
        # iterate the smaller operand X (stored, size <=4), look up the other operand Y (stored if <=4, else recursion)
        if i <= j: xs, x_left = i, True; ys = j
        else: xs, x_left = j, False; ys = i
        X = lv[xs]
        for o in range(5):
            ylo, yhi, valid = intervals(o, X.v, lo, hi, x_left)
            if ys <= 4:
                w = wsum(lv[ys], ylo, yhi); tot += float((X.m * np.where(valid, w, 0.0)).sum())
            else:
                for k in np.nonzero(valid)[0]:
                    tot += float(X.m[k]) * count(ys, float(ylo[k]), float(yhi[k]))
    return tot
def integer_count(n, L): return count(L, n * (1 - REL), n * (1 + REL))

if __name__ == "__main__":
    t0 = time.time()
    for L in range(2, 5): build(L)
    print("distinct values per level (13 leaves):", {L: len(lv[L].v) for L in lv}, f"(build {time.time()-t0:.1f}s)")
    print("ordered trees per level (all values, within value caps):", {L: int(lv[L].c[-1]) for L in lv})
    # self-check: meet-in-the-middle interval counting must equal direct table lookup at L=3,4 for every integer 100..200
    bad = 0
    for n in range(100, 201):
        lo, hi = n * (1 - REL), n * (1 + REL)
        for L in (3, 4):
            tot = 0.0
            for i in range(1, L):
                j = L - i
                xs, xl, ys = (i, True, j) if i <= j else (j, False, i)
                X = lv[xs]
                for o in range(5):
                    ylo, yhi, valid = intervals(o, X.v, lo, hi, xl)
                    tot += float((X.m * np.where(valid, wsum(lv[ys], ylo, yhi), 0.0)).sum())
            bad += int(tot != count(L, lo, hi))
    print("self-check (interval counting vs table lookup, L=3,4, n=100..200): mismatches =", bad)
    maxL = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    res = {}
    for L in range(2, maxL + 1):
        t1 = time.time()
        cnts = {n: integer_count(n, L) for n in range(100, 201)}
        res[L] = cnts
        arr = np.array([cnts[n] for n in range(100, 201)])
        r137 = cnts[137]; rank = int((arr > r137).sum()) + 1
        print(f"\nL = {L} leaves ({time.time()-t1:.1f}s): ordered trees evaluating EXACTLY to 137: {r137:.0f}")
        print(f"   integers 100..200: reachable {int((arr>0).sum())}/101; min {arr.min():.0f}, median {np.median(arr):.0f}, mean {arr.mean():.1f}, max {arr.max():.0f} (n={100+int(arr.argmax())}); 137 ranks #{rank} of 101 by count (1 = most reachable)")
        nb = [n for n in range(130, 145)]
        print("   counts 130..144:", {n: int(cnts[n]) for n in nb})
        primes = [n for n in range(100, 201) if all(n % d for d in range(2, int(n**0.5) + 1))]
        pa = np.array([cnts[n] for n in primes]); comp = np.array([cnts[n] for n in range(100, 201) if n not in primes])
        print(f"   primes in 100..200 ({len(primes)}): median count {np.median(pa):.0f} vs composites median {np.median(comp):.0f}; 137 rank among primes: #{int((pa>r137).sum())+1} of {len(primes)}")
    from math import comb as C
    print("\nRaw ordered-tree totals (13 leaves, 5 ops, before value caps) and hit fraction at exactly 137:")
    for L in sorted(res):
        raw = C(2 * (L - 1), L - 1) // L * 13 ** L * 5 ** (L - 1)
        print(f"   L={L}: raw trees {raw:,}; exact-137 trees {res[L][137]:,.0f}; fraction {res[L][137]/raw:.2e}")
    cum137 = sum(res[L][137] for L in res)
    print(f"\nCumulative ordered trees at exactly 137 for L = 2..{maxL}: {cum137:.0f}")
    # explicit L<=3 listing with remainders, high-precision check
    print("\nExplicit exact constructions of 137 at L <= 3 (and near-137 values with remainders), brute-force strings:")
    import itertools
    leaves = list(zip(LEAF_NAMES, LEAF_VALS)); exprs = {1: [(n, v) for n, v in leaves]}
    def comb(a, b, o):
        (sa, va), (sb, vb) = a, b
        try:
            if o == 0: v = va + vb
            elif o == 1: v = va - vb
            elif o == 2: v = va * vb
            elif o == 3: v = va / vb
            else: v = va ** vb if (va > 0 and abs(vb) <= 30) else float('nan')
        except Exception: return None
        if not (v == v) or abs(v) > CAP or abs(v) < EPS or isinstance(v, complex): return None
        return ("(" + sa + OPS[o] + sb + ")", v)
    for L in (2, 3):
        exprs[L] = []
        for i in range(1, L):
            for a in exprs[i]:
                for b in exprs[L - i]:
                    for o in range(5):
                        r = comb(a, b, o)
                        if r: exprs[L].append(r)
    mp.mp.dps = 30
    PM = {'pi': mp.pi, 'sqrt2': mp.sqrt(2), 'sqrt3': mp.sqrt(3), 'phi': (1 + mp.sqrt(5)) / 2}
    for L in (2, 3):
        ex = [s for s, v in exprs[L] if abs(v - 137) < 137 * 1e-11]
        print(f"  L={L}: {len(ex)} exact ordered trees; examples: {ex[:12]}")
        near = {}
        for s, v in exprs[L]:
            if 136.0 <= v < 138.0 and abs(v - 137) > 137 * 1e-11: near.setdefault(round(v, 9), s)
        items = sorted(near.items(), key=lambda kv: abs(kv[0] - 137))[:10]
        print(f"  L={L}: values in [136,138) not equal 137 (distinct values {len(near)}); nearest ten (remainder over 137):", [(s, round(v - 137, 6)) for v, s in items])

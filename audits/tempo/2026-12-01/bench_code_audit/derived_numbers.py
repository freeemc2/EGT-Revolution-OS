# TEM-11 derived numbers. READ-ONLY on repo. All outputs labelled DERIVED or MEASURED(capture).
import json, math, glob, numpy as np
R='/workspace/egt_fresh/code/teensy_ads1256/'
# --- ADS1256 LSB (derived from code constants: Vref 2.5 V, PGA 64, 24 bit)
vref, pga = 2.5, 64
lsb = (2*vref/pga)/2**24
print(f"DERIVED LSB = {lsb*1e9:.4f} nV  (code literal egt_counts_to_ft.py L34 = 4.657 nV)")
# --- K0 (egt_counts_to_ft.py L142: algebraically LSB*1e15/(2 pi A_bore); mu0, N, L, M cancel)
A = math.pi*(3.5*0.0254/2)**2
K0 = 4.657e-9*1e15/(2*math.pi*A)
print(f"DERIVED A_bore = {A:.6f} m^2 ; K0 = {K0:.6e} fT*Hz/count")
for f in (16,60):
    print(f"DERIVED fT/count @ {f} Hz = {K0/f:.4e}  ({K0/f/1e6:.2f} nT/count)")
Bres=12.09776
cnt=Bres/(K0/16)
print(f"DERIVED B_res(12.09776 fT asserted) @16 Hz = {cnt:.3e} counts = {cnt*lsb*1e9:.3e} nV ; 1 LSB is {1/cnt:.2e} x B_res-equivalent")
# --- lattice identity: B_res = 7 u_min^4 independent of a (lattice-refinement.py L131-145)
for a in (1.0, 1/402, 1e-3):
    n=3
    idx=np.array([(0,0,0),(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)])
    umin=(Bres/7)**0.25
    C=a*umin
    u=[umin if tuple(i)==(0,0,0) else C/(a*np.linalg.norm(i)) for i in idx]
    print(f"DERIVED a={a:.5g}: sum u^4 = {sum(x**4 for x in u):.6f}  (identity 7*u_min^4 = {7*umin**4:.6f}; u_min={umin:.6f}) -- a cancels algebraically")
# --- canon |C|^2 and kappa
r=2.5; Cm=(1+2*r)*math.exp(-r/3)
print(f"DERIVED |C(2.5)|={Cm:.6f}  |C|^2={Cm**2:.6f}  (code literal 6.7995)  2/pi={2/math.pi:.6f}  (code literal 0.6370)")
print(f"DERIVED 7*umin^4 with u_min^4=B_res/7: no coil quantity enters; lambda: cr_coil_set L13 lambda=1 vs two_rocks_universe L27 lambda=0.001 (hard-coded)")
# --- drive current sensitivity to coil R (0.262 code vs user-stated 0.5/0.4/0.3)
for Rc in (0.262,0.5,0.4,0.3):
    print(f"DERIVED I_drive(R_series 220 + R_coil {Rc}) = {3.3/(220+Rc)*1e3:.4f} mA (square 0..3.3 V DC value; ignores pin Z 20-60 ohm)")
print(f"DERIVED max spread across 0.3..0.5 ohm: {(0.5-0.3)/220.4*100:.3f} %")
# --- MEASURED: round rate and dt jitter from captures
for fn in ('data/ads1256_belowfloor_20261114_103824.jsonl','data/egt_bare_rest_20261115_110012.jsonl','data/egt_forward_20261115_112023.jsonl'):
    t=[]
    for ln in open(R+fn):
        try:
            d=json.loads(ln)
        except: continue
        if 't_us' in d and 'ch' in d: t.append(d['t_us'])
        elif 'wall_us' in d and 'ch' in d and 't_us' in d: t.append(d['t_us'])
    if len(t)>100:
        t=np.array(t,float); dt=np.diff(t); dt=dt[(dt>0)]
        print(f"MEASURED {fn.split('/')[-1]}: n={len(t)} median dt={np.median(dt):.1f} us -> {1e6/np.median(dt):.1f} rounds/s ; mean-dt rate {1e6/dt.mean():.1f}; dt p1/p99 = {np.percentile(dt,1):.0f}/{np.percentile(dt,99):.0f} us; max {dt.max():.0f}")
    else:
        print('no t_us rows in',fn, len(t))

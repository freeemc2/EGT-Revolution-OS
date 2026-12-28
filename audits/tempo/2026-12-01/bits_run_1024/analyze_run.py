# TEM-11/12 analysis of conduit_scaleup_1024_20261201_102620 (DragonsEye). Read-only.
# Inputs are TRANSCRIBED from a read-only dump of the run JSON (sha256 3E938F19...BE91); script constants are from
# conduit_scaleup_1024.py (sha256 95C75E20...59EB). Labels: M measured (in JSON), D derived here.
import numpy as np, math, json
errA=[13,18,72,73,96,120,206,273,331,422,544,587,617,634,635,668,673,676,713,720,726,732,779,853,888,898,966,970,974]
errF=[13,18,29,33,48,70,72,73,96,120,133,162,168,169,206,207,216,217,234,246,273,289,330,331,374,413,418,422,424,476,497,522,531,544,577,587,602,608,609,617,624,629,634,635,636,638,648,649,651,658,662,668,672,673,676,687,699,705,713,714,720,725,726,732,754,779,780,793,798,853,888,897,898,921,934,940,966,970,972,973,974,999,1006,1023]
assert len(errA)==29 and len(errF)==84
N=1024; dur=869.791044899961; SYM=0.5; SETTLE=0.25
bits=np.random.RandomState(242).randint(0,2,size=N)           # script L180-181
out={}
out['dur_check_N_over_dur']=N/dur
out['ones']=int(bits.sum()); out['zeros']=int(N-bits.sum())
prev=-1; chg=0; on_t=0; off_t=0; trans_idx=[]
for i,b in enumerate(bits):
    if b!=prev:
        chg+=1; trans_idx.append(i)
        if b==1: on_t+=1
        else: off_t+=1
        prev=b
out['toggles']=chg; out['toggle_on']=on_t; out['toggle_off']=off_t
# sleep budget from the script: per bit start_stream 0.05 + 0.02 + capture 0.5 + stop 0.08 ; toggle: settle 0.25 + (0.2 on | 0.1 off)
per_bit=0.05+0.02+SYM+0.08
exp=N*per_bit+chg*SETTLE+on_t*0.2+off_t*0.1
out['expected_duration_from_sleeps_s']=exp
out['measured_minus_expected_s']=dur-exp
out['measured_s_per_bit']=dur/N
out['ceiling_1_over_SYM']=1/SYM
out['ceiling_with_per_bit_overhead']=1/per_bit
out['ceiling_no_toggles_incl_overhead']=N/(N*per_bit)
# error stats
for name,err in (('adaptive',errA),('fixed',errF)):
    e=np.zeros(N,bool); e[err]=True
    k=len(err); p=k/N
    # Wilson 95%
    z=1.96; c=(p+z*z/(2*N))/(1+z*z/N); h=z*math.sqrt(p*(1-p)/N+z*z/(4*N*N))/(1+z*z/N)
    H=lambda x: 0 if x in (0,1) else -x*math.log2(x)-(1-x)*math.log2(1-x)
    out[name]={'errors':k,'ber':p,'wilson95':[c-h,c+h],'bits_correct':N-k,'correct_per_s':(N-k)/dur,
               'bsc_capacity_bits_per_use':1-H(p),'bsc_info_rate_b_s':(1-H(p))*N/dur,
               'errors_on_sent1':int(e[bits==1].sum()),'errors_on_sent0':int(e[bits==0].sum()),
               'errors_at_toggle_bit':int(e[trans_idx].sum()),'toggle_bits':len(trans_idx),
               'err_in_pairs_adjacent':int(sum(1 for a,b in zip(err,err[1:]) if b==a+1)),
               'first_half_errors':int((np.array(err)<512).sum()),'second_half_errors':int((np.array(err)>=512).sum()),
               'last_128_errors':int((np.array(err)>=896).sum())}
# amplitude stats (M, from JSON) -> separation
on_m,on_s,off_m,off_s=1475.2474473525874,243.64619474847203,2329.8044782065676,99.15481195536377
d=(off_m-on_m)/math.sqrt((on_s**2+off_s**2)/2)
Q=lambda x:0.5*math.erfc(x/math.sqrt(2))
out['dprime']=d; out['gauss_BER_equal_var_midthreshold']=Q(d/2)
out['z_EL_def']=(off_m-on_m)/math.sqrt(on_s**2+off_s**2)
out['amp_gap']=off_m-on_m
# calibration vs run
out['cal_on']=1104.990362930445; out['cal_off']=2299.1481669870127
out['on_mean_shift_cal_to_run']=on_m-1104.990362930445
# chance test: p(BER<=29/1024 | p=0.5)
from math import comb, log
lp=sum(comb(N,i) for i in range(0,30))/2**N
out['p_value_vs_chance_0.5']=lp
# rate of 'correct bits' vs earlier runs
out['earlier_runs']={'20261130_203551':{'dur':1501.4702055,'rate':0.681998214982218,'errs':359,'settle':0.5},
                     '20261201_100302':{'dur':995.9118442,'rate':1.0282034559217983,'errs':461,'settle':0.5}}
for k,v in out['earlier_runs'].items(): v['ber']=v['errs']/N
# calibration duration estimate (script L137: 2x32 symbols) and mtime cross-check
cal=0.5+0.3+0.1+SETTLE+32*per_bit+0.2+SETTLE+32*per_bit+0.3
out['cal_duration_est_s']=cal
print(json.dumps(out,indent=1,default=float))
json.dump(out,open('analysis_out.json','w'),indent=1,default=float)

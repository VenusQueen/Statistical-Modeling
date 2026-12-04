"""Reproducible educational statistical inference simulations."""
import argparse
import csv
import math
import random
import statistics as st
from pathlib import Path

def percentile(values,p):
    if not values or not 0<=p<=1:
        raise ValueError("Invalid percentile")
    x=sorted(values); i=(len(x)-1)*p
    lo=math.floor(i); hi=math.ceil(i)
    return x[lo]+(i-lo)*(x[hi]-x[lo])

def bootstrap_mean_ci(x,rng,B=500):
    if len(x)<2 or B<2:
        raise ValueError("Need at least two observations and replicates")
    means=[math.fsum(rng.choices(x,k=len(x)))/len(x) for _ in range(B)]
    return percentile(means,.025),percentile(means,.975)

def normal_mean_ci(x):
    if len(x)<2: raise ValueError("Need at least two observations")
    m=st.mean(x); se=st.stdev(x)/math.sqrt(len(x))
    return m-1.96*se,m+1.96*se

def permutation_test(a,b,rng,B=999):
    """Two-sided randomization test under exchangeability; plus-one correction."""
    if not a or not b or B<1: raise ValueError("Invalid sample or replicates")
    observed=abs(math.fsum(a)/len(a)-math.fsum(b)/len(b))
    pooled=list(a)+list(b); n=len(a)
    exceed=0
    for _ in range(B):
        rng.shuffle(pooled)
        exceed+=abs(math.fsum(pooled[:n])/n-math.fsum(pooled[n:])/len(b))>=observed-1e-12
    return (1+exceed)/(1+B)

def run(out,reps=200,seed=42):
    rng=random.Random(seed)
    rows=[]
    for dist in ("normal","exponential"):
        true_mean=1.
        for n in (15,60):
            stats={m:[] for m in ("normal_approx","percentile_bootstrap")}
            for _ in range(reps):
                x=[rng.gauss(1,1) if dist=="normal" else rng.expovariate(1) for _ in range(n)]
                for name,(lo,hi) in (("normal_approx",normal_mean_ci(x)),("percentile_bootstrap",bootstrap_mean_ci(x,rng))):
                    stats[name].append((lo<=true_mean<=hi,hi-lo))
            for name,v in stats.items():
                coverage=st.mean(x[0] for x in v)
                rows.append(dict(distribution=dist,n=n,method=name,replicates=reps,coverage=coverage,mc_se=math.sqrt(coverage*(1-coverage)/reps),mean_width=st.mean(x[1] for x in v)))
    power=[]
    for shift in (0.,.5,1.):
        rejected=0
        for _ in range(reps):
            a=[rng.gauss(0,1) for _ in range(20)]
            b=[rng.gauss(shift,1) for _ in range(20)]
            rejected+=permutation_test(a,b,rng,B=199)<=.05
        rate=rejected/reps
        power.append(dict(mean_shift=shift,replicates=reps,rejection_rate=rate,mc_se=math.sqrt(rate*(1-rate)/reps)))
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    for name,data in (("interval_coverage.csv",rows),("permutation_rejection.csv",power)):
        with (out/name).open("w",newline="") as f:
            w=csv.DictWriter(f,fieldnames=list(data[0]));w.writeheader();w.writerows(data)
        print(name)
        for row in data: print(row)
    return rows,power

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out",default="results");p.add_argument("--reps",type=int,default=200)
    a=p.parse_args()
    if a.reps<1:p.error("--reps must be positive")
    run(a.out,a.reps)

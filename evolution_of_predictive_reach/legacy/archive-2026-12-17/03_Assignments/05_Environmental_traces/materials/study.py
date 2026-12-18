"""Replay the two histories, controls, signal scores and objections. See README.md."""
from __future__ import annotations
import argparse
from concurrent.futures import ProcessPoolExecutor
import hashlib
import json
from pathlib import Path
from trace import BASE, READ, COPY, B, SEED, WINDOW, FLOOR, moments, bits, measure, public_bounds, run, np
from scipy.optimize import brentq

ROOT = Path(__file__).resolve().parent
MENU = tuple(range(9))
CASES = {"reference":(320,.5),"scan_hit":(5000,.89)}
PRICES = (.05,.10,.15,.20,.25,.50)
COMMON = (0.,.05,.10,.15,.20,.25,.30,.50,1.)
HASH = {"priced_relay.py":"f3c44e81efd83715dde60f6c083cf5adacdf63fbc4d2579fa3f0b47bcd1380d9",
        "benchmark_04.json":"2a1d5d4cde0217fc30c5e1fdf7cbaed54d65068b652e21794b79a634cc3b3d7b"}


def checks():
    for fname,digest in HASH.items():
        if hashlib.sha256((ROOT/"source"/fname).read_bytes()).hexdigest()!=digest:
            raise ValueError("input mismatch "+fname)


def resolution(n,s):
    """One comparator of Z-(1-s)Y, exact field limit, and current contact choices.

    Strong convexity plus Holder give the comparator bound. It observes only
    which side has more old marks after subtracting the fresh contribution.
    """
    a,b = COPY/(1+n), -COPY*n/(1+n)
    M,L = moments(a,b,s,4)
    c = L[1]
    lo = max(0.,s*M[2]**1.5/M[4]**.5-abs(c-(1-s)))
    sign_low = bits(a+b*c)+.5*b*b*lo**2/np.log(2.)
    w = measure(n,s,MENU)
    # For 0<s<=1/2 the comparator recovers the penultimate action exactly a.s.
    guaranteed = w[1,0] if 0<s<=.5 else sign_low
    return dict(C=c,M2=M[2],M4=M[4],contact_bits=w,
                comparator_bound=sign_low,guaranteed=guaranteed,
                exact_field_interval=public_bounds(n,s),
                signed_lags=[a+b*(1-s)]+[b*(1-s)*s**i for i in range(1,4)],
                flip_age2=b*s*(1-s),flip_age2_donor=0.)

def panel(row,A,s):
    """Give every buffer/sensor the same law. Keep live N,R for the paired test."""
    n,r = row["N"],row["R"]
    res = resolution(n,s)
    w = res["contact_bits"]
    donor = measure(n,s,MENU,mode="donor")
    forecast = measure(n,s,(1,),details=True)[1]
    alt = measure(n,s,(1,),mode="donor",details=True)[1]
    transfers = []
    for c,d in zip(forecast,alt):
        p,t = c[0]
        pp,u = d[0]
        def evaluate(mass,signed,trained):
            return np.sum(((mass+signed)*np.log2(1+trained)+
                           (mass-signed)*np.log2(1-trained))*.5)
        transfers.append([evaluate(p,t,u/pp),evaluate(pp,u,t/p)])
    return dict(N=n,R=r,**res,
                residuals=np.diff(w[:,1])-w[:-1,1]/(np.arange(1,4)+BASE+READ),
                live_g=(A*r*w-BASE-READ*np.arange(9))/np.arange(1,5)[:,None]-1,
                donor_bits=donor,
                donor_g=(A*r*donor-BASE-READ*np.arange(9))/np.arange(1,5)[:,None]-1,
                live_minus_donor_increment=np.diff(w[:,1])-np.diff(donor[:,1]),
                log_transfer=transfers,
                max_sensor_bill_lower=A*r*res["guaranteed"]-1-BASE,
                max_per_contact=(A*r*w[0,8]-1-BASE)/8,
                max_exact_bill=A*r*res["exact_field_interval"]-1-BASE,
                deposited=n,stock_before_release=n/(1-s),outflow=n,
                after_release=s*n/(1-s),mass_by_age_1_to_4=[n*(1-s)*s**i for i in range(4)],
                stock_older_share=s**4)

def threshold():
    """First resident on the low-density branch: where frozen g3 changes sign."""
    from trace import one
    def f(c):
        n = brentq(lambda n:5000*one(n,.89)-(1+n)*(1+c),0,7)
        w = measure(n,.89)[:,0]
        return ((2+c)*w[2]/w[1]-3-c)/3
    return brentq(f,.30,.5)

def condensed(rows,fee):
    w = rows[0]["W"]
    return dict(total=fee,g2=rows[0]["g"][1],g3=rows[1]["g"][2],
                freeze_g3=((2+fee)*w[2]/w[1]-3-fee)/3,
                stages=[dict(N=r["N"],R=r["R"],sustained=r["sustained"],
                             min_x=r["min_x"],g=r["g"]) for r in rows])

def worker(task):
    tag,A,s,kind,item = task
    kwargs = dict(A=A,s=s)
    if kind=="single":
        params = {"live":{}, "donor":dict(mode="donor"),"pristine":dict(cut=0,method="BDF"),
                  "freeze1":dict(cut=1), "freeze2":dict(cut=2),
                  "follow":dict(mode="follow",method="BDF"),
                  "blind":dict(contacts=(0,)), "bypass":dict(order=(1,3,2,4)),
                  "relay":dict(mode="relay",contacts=(0,),base=0.,method="BDF"),
                  "relay_charge":dict(mode="relay",contacts=(0,),base=BASE+READ,method="BDF"),
                  "eight":dict(contacts=(8,)),
                  "identical_charge_no_cue":dict(contacts=(0,),base=BASE+READ)}[item]
        result = run(**kwargs,**params)
    elif kind=="price":
        result = dict(live=run(**kwargs,contacts=MENU,price=item),
                      freeze1=run(**kwargs,contacts=MENU,price=item,cut=1))
        if item in (.05,.50):
            result["donor"] = run(**kwargs,contacts=MENU,price=item,mode="donor")
    elif kind=="cost":
        result = condensed(run(**kwargs,base=item,price=0.,order=(1,2,3),sample=False),item)
    elif kind=="edge":
        result = condensed(run(**kwargs,order=(1,2,3),sample=False,method="BDF"),BASE+READ)
    else:
        raise ValueError(kind)
    return tag,kind,str(item),result

def study(workers=1):
    checks()
    data = {"parameters":dict(A_s=CASES,copy=COPY,seed=SEED,window=[WINDOW[0],WINDOW[-1]],
                              floor=FLOOR,base=BASE,price=READ,menu=MENU,
                              fee_for_neutral_freeze_5000=threshold(),hashes=HASH)}
    tasks=[]
    for tag,(A,s) in CASES.items():
        data[tag]={"single":{},"price":{},"cost":{}}
        for kind,items in [
                ("single",["live","donor","pristine","freeze1","freeze2","follow",
                           "blind","bypass","relay","relay_charge","eight","identical_charge_no_cue"]),
                ("price",PRICES),("cost",COMMON)]:
            tasks += [(tag,A,s,kind,item) for item in items]
    data["scan_hit"]["edge"]={}
    tasks.extend(("scan_hit",5000,i/1000,"edge",i/1000) for i in range(880,901))
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for tag,kind,key,output in pool.map(worker,tasks):
            data[tag][kind][key]=output
    for tag,(A,s) in CASES.items():
        d = data[tag]
        d["common"] = {str(row["probe"]):panel(row,A,s) for row in d["single"]["live"]}
        d["expanded_reader"] = {p:panel(item["live"][-1],A,s) for p,item in d["price"].items()}
        # Does the final one-sample population use the earlier task better?
        rows=d["single"]["live"]
        d["decomposition"] = [dict(step=k+1,
              memory=rows[k]["W"][k+1]-rows[k]["W"][k],
              law=rows[k+1]["W"][k+1]-rows[k]["W"][k+1],
              net=rows[k+1]["W"][k+1]-rows[k]["W"][k])
              for k in range(1 if tag=="reference" else 2)]
    return data

def encode(x):
    if isinstance(x,np.ndarray):
        return x.tolist()
    if isinstance(x,np.generic):
        return x.item()
    raise TypeError(type(x))

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output",type=Path,help="exclusive creation, default summary only")
    parser.add_argument("--workers",type=int,default=1)
    args=parser.parse_args()
    data=study(args.workers)
    if args.output:
        with args.output.open("x",encoding="utf8") as fp:
            json.dump(data,fp,default=encode,indent=2,allow_nan=False)
            fp.write("\n")
    for tag in CASES:
        d=data[tag]
        print(tag)
        for key in ("relay","live","freeze1","donor"):
            rows=d["single"][key]
            print(key,rows[-1]["sustained"],"bits",rows[-1]["frontier"],
                  "gross",rows[-1]["gross"])

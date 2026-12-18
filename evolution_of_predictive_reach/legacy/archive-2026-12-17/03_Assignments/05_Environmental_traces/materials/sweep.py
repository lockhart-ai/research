"""Numerical sensitivity scan. No parameter was calibrated to a biological system."""
from trace import run
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import csv
import argparse

def evaluate(args):
    A,i = args
    s = i/100
    common = dict(A=A,s=s,method="BDF",sample=False)
    r,t = run(**common,order=(1,2))
    w = r["W"]
    frozen = (2.1*w[2]/w[1]-3.1)/3
    g2,g3 = r["g"][1],t["g"][2]
    first = (1,1) in r["sustained"]
    second = (2,1) in t["sustained"]
    out = dict(A=A,retention=s,N1=r["N"],g2=g2,g3_early=r["g"][2],
               min1=r["min_x"][0],N2=t["N"],min2=t["min_x"][1],
               g3=g3,freeze_g3=frozen,min3="",end3="",g4="",
               sequence=0,new_advantage=0)
    if first and second and g2>0 and g3>0:
        u = run(**common,order=(1,2,3))[2]
        third = (3,1) in u["sustained"]
        out.update(min3=u["min_x"][2],end3=u["x"][2],g4=u["g"][3],
                   sequence=int(third),new_advantage=int(third and frozen<0))
    return out

def collect(workers):
    inputs = [(A,i) for A in [20,80,320,5000] for i in range(100)]
    if workers>1:
        with ProcessPoolExecutor(max_workers=workers) as ex:
            return list(ex.map(evaluate,inputs,chunksize=3))
    return [evaluate(arg) for arg in inputs]

def display(rows):
    for A in (20,80,320,5000):
        work = [r for r in rows if int(r["A"])==A]
        print(A)
        for name,p in (("g2 positive", lambda r:float(r["g2"])>0),
                       ("both grow",lambda r:r["min3"]!=""),
                       ("both sustain",lambda r:int(r["sequence"])),
                       ("new advantage",lambda r:int(r["new_advantage"]))):
            keep = [r["retention"] for r in work if p(r)]
            print(name,len(keep),keep)

if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output",type=Path,help="exclusive creation, default summary only")
    parser.add_argument("--workers",type=int,default=1)
    args = parser.parse_args()
    data = collect(args.workers)
    if args.output:
        with args.output.open("x",newline="",encoding="utf8") as fh:
            writer = csv.DictWriter(fh,fieldnames=list(data[0]),lineterminator="\n")
            writer.writeheader()
            writer.writerows(data)
    display(data)

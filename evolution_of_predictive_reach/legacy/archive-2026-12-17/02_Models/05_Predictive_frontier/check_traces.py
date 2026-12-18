"""Audit balances and reported persistence from raw histories. No external libraries."""
from pathlib import Path
from csv import DictReader
import sys
from collections import Counter


def audit(paths):
    n=steps=0
    distribution=Counter()
    for directory in paths:
        root=Path(directory)
        for info in DictReader((root/'runs.csv').open()):
            name=info['case']
            path=root/(name+'_'+info['seed']+'.csv')
            T=int(info['T']); V=int(info['V']); N=int(info['cap'])
            hist=[0]*(N+1)
            rowc=0; maxerr=0
            with path.open() as trace:
                for row in DictReader(trace):
                    t=int(row['time'])
                    if t!=rowc: raise ValueError(path)
                    I,C,D,R,W,E=[int(row[k]) for k in ('input','captured','natural','transfer','heat','stock')]
                    if t==0:E0=E
                    if t==T//2:C0=C
                    if not (E0+C==D+W+E and R==W and 0<=C<=I and abs(I-4*float(info['S'])*V*t)<=.51):
                        raise ValueError((path,t,"accounting"))
                    dens=[float(row['x'+str(i)]) for i in range(N+1)]
                    observed=sum(j*x for j,x in enumerate(dens))
                    implied=float(row['mean_q'])*(float(row['pairs'])+float(row['solitary']))
                    if min(dens)<0 or abs(observed-implied)>1.e-6 or abs(sum(dens)-float(row['pairs']))>1.e-7:
                        raise ValueError((path,t,"population"))
                    if t>T//2:
                        for i,x in enumerate(dens): hist[i]+=int(x>=.5)
                    rowc+=1
            depth=max([-1]+[j for j,k in enumerate(hist) if 10*k>=9*(T-T//2)])
            if depth!=int(info['h90']) or rowc!=T+1 or abs((C-C0)/(32*V*(T-T//2))-float(info['load']))>1.e-8:
                raise ValueError((path,"summary"))
            n+=1;steps+=rowc;distribution[name,depth]+=1
    print(f"{n} runs, {steps} sampled states. Stock, population, work and frontier checks passed.")
    for (name,d),count in sorted(distribution.items()):
        print(name,d,count)

if __name__=='__main__':
    audit(sys.argv[1:] or ['runs','parts_runs','controls'])

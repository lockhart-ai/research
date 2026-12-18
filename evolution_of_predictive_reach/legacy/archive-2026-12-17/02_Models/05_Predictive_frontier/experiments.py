"""Build assembly.cpp in a temporary directory and run the fixed experiment set.

    python experiments.py --jobs 4 --out results

Use --quick to run one seed per case. Standard library only, Python 3.10+,
C++17, and g++. Distributions in the C++ standard library vary by platform.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor
import csv
from io import StringIO
from pathlib import Path
from statistics import fmean, median
import subprocess as sp
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
# All optional settings override the same baseline. Each trial starts fresh.
CASES = {
    'paired': (16,dict()),
    'split': (12,dict(mode='split',mu=.008)),
    'build': (16,dict(mode='build',mu=0)),
    'build_off': (8,dict(mode='build',mu=0,eta=0)),
    'build_low': (8,dict(mode='build',mu=0,eta=.00003)),
    'build_solo': (8,dict(mode='build_alone',mu=0)),
    'blind': (8, dict(mode='blind')),
    'fully_exposed': (8,dict(mode='exposed')),
    'no_observer': (8,dict(mode='no_observer')),
    'no_joint_gain': (8,dict(mode='no_bonus',B=2)),
    'zero_cap': (8,dict(cap=0)),
    'one_cap': (8,dict(cap=1)),
    'fixed_observer': (8,dict(mode='fixed_observer',nu=0)),
    'half_assortment': (8,dict(r=.5)),
    'eight_percent': (8,dict(mode='partial')),
    'from_low_density': (8,dict(mode='founders')),
    'no_mode_switch': (8,dict(sigma=0)),
    'half_step': (6,dict(steps=80)),
    'half_size': (6,dict(V=500)),
    'larger_cap': (6,dict(cap=32)),
    'abundant': (8,dict(S=3120,B=19.5,cap=24,steps=160)),
    'supply_only': (6,dict(S=2480,steps=160)),
    'low_supply': (6,dict(S=120)),
    'below_threshold': (6,dict(S=18)),
    'split_slow': (6,dict(mode='split',mu=.002)),
    'split_matched_rate': (6,dict(mode='split',mu=.001)),
    'smaller_mu': (6,dict(mu=.0002,nu=.0002)),
    'protected_baseline': (6,dict(S=620,B=19.5,cap=24,steps=80)),
}
# Independent, paid modifications to the two parts. No upward variation at birth.
PARTS=dict(mode='parts',mu=0.,eta=.00060,loss=.009)
for name, count, changes in [
        ('parts',16,{}),
        ('parts_off',8,dict(eta=0)),
        ('parts_alone',8,dict(mode='parts_alone')),
        ('parts_blind',8,dict(mode='parts_blind')),
        ('parts_exposed',8,dict(mode='parts_exposed')),
        ('parts_fixed',8,dict(nu=0.,steps=160)),
        ('parts_half_step',6,dict(steps=80)),
        ('parts_half_size',6,dict(V=500)),
        ('parts_large_cap',6,dict(cap=32)),
        ('parts_slow',6,dict(eta=.00015,loss=.0005)),
        ('parts_mixed',6,dict(r=.5,steps=80)),
        ('parts_one_cap',6,dict(cap=1)),
        ('parts_low',6,dict(S=120)),
        ('parts_low_fine',6,dict(S=120,steps=160)),
        ('parts_general',8,dict(mode='parts_general')),
        ('parts_origin',8,dict(mode='parts_origin')),
        ('parts_abundant',6,dict(S=3120,B=19.5,cap=24,steps=160)),
        ('parts_supply',6,dict(S=2480,steps=160))]:
    CASES[name]=(count,{**PARTS, **changes})
DEFAULT = dict(mode='paired',T=1200,V=1000,steps=40,S=620,B=15.5,
               cap=20,mu=.001,r=1.,nu=.002,sigma=.001,eta=.00015,loss=.0005)
MEASURES=['front','observer_front','mean_q','pair_q','solitary','pairs',
          'observers','expected_load','zero_pairs','classes']


def save(path,rows):
    with path.open('x',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)


def trial(args):
    exe,out,label,seed,full=args
    cfg={**DEFAULT,**CASES[label][1]}
    command=[str(exe),cfg['mode'],str(seed),*[str(v) for k,v in cfg.items() if k!='mode']]
    proc=sp.run(command,text=True,capture_output=True)
    if proc.returncode:
        raise RuntimeError(f'{command} {proc.stderr}')
    vals=list(csv.DictReader(StringIO(proc.stdout)))
    if full or (seed==1 and label in ('paired','build','split','blind','build_off','abundant','parts','parts_off','parts_abundant')):
        (out/f'{label}_{seed}.csv').write_text(proc.stdout,encoding='utf-8')
    if len(vals)!=cfg['T']+1 or any(int(x['balance']) or int(x['input'])<int(x['captured']) for x in vals):
        raise RuntimeError("budget or trace failure")
    last=vals[-1]; mid=len(vals)//2; tail=vals[mid+1:]
    def delta(key):
        return int(last[key])-int(vals[mid][key])
    obs={key:fmean(float(x[key]) for x in tail) for key in MEASURES}
    # Count each depth in its own right. A high mutant once is not persistence.
    hist=[sum(float(x[f'x{d}'])>=.5 for x in tail)/len(tail) for d in range(cfg['cap']+1)]
    def depth(fraction):
        return max([-1]+[d for d,share in enumerate(hist) if share>=fraction])
    load=delta('captured')/(4*cfg['V']*len(tail)*8)
    # 1/8 units of exported work per unit of reinvested work (0.10/0.80).
    return dict(case=label,seed=seed,**cfg,**obs,load=load,
                h90=depth(.90),h50=depth(.5),h99=depth(.99),
                all_depths_90=sum(v>=.9 for v in hist),zero_occupancy=hist[0],
                front_median=median(int(x['front']) for x in tail),
                hit12=next((int(x['time']) for x in vals if int(x['front'])>=12),-1),
                last_z=float(last['solitary']),balance=int(last['balance']),
                upgrades=int(last['up']),downgrades=int(last['down']),
                end_input=int(last['input']),end_capture=int(last['captured']),
                end_stock=int(last['stock']),start_stock=int(vals[0]['stock']),
                end_natural=int(last['natural']),end_heat=int(last['heat']))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--jobs',type=int,default=3)
    parser.add_argument('--out',type=Path,default=Path('results'))
    parser.add_argument('--quick',action='store_true')
    parser.add_argument('--traces',action='store_true')
    parser.add_argument('--cases',nargs='+',choices=list(CASES))
    args=parser.parse_args()
    labels=args.cases or list(CASES)
    args.out.mkdir(exist_ok=False,parents=True)
    with TemporaryDirectory() as tmp:
        exe=Path(tmp)/'assembly'
        sp.run(['g++','-O3','-std=c++17',str(HERE/'assembly.cpp'),'-o',str(exe)],check=True)
        jobs=[(exe,args.out,k,s,args.traces) for k in labels
              for s in range(1,2 if args.quick else CASES[k][0]+1)]
        rows=[]
        with ThreadPoolExecutor(args.jobs) as pool:
            for row in pool.map(trial,jobs):
                rows.append(row)
                print(f"{row['case']:20s} {row['seed']:2d} {row['h90']:2d} {row['mean_q']:.4f} {row['load']:.3f}",flush=True)
        save(args.out/'runs.csv',rows)
        summary=[]
        for name in labels:
            cases=[r for r in rows if r['case']==name]
            summary.append(dict(case=name,seeds=len(cases),
               **{k:fmean(c[k] for c in cases) for k in MEASURES+['load','zero_occupancy','upgrades','downgrades']},
               h90_med=median(c['h90'] for c in cases),h90_lo=min(c['h90'] for c in cases),
               h90_hi=max(c['h90'] for c in cases),h50_med=median(c['h50'] for c in cases),
               h99_med=median(c['h99'] for c in cases),never_12=sum(c['hit12']<0 for c in cases)))
        save(args.out/'summary.csv',summary)
        print(len(rows),'runs. every recorded balance was zero.')


if __name__=='__main__':
    main()

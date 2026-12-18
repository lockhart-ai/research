from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import subprocess as sp
s=Path('coevolve.c').read_text()
s=s.replace('const double mu =','const double leak = argc > 7 ? atof(argv[7]) : 0;\n    const double mu =').replace('beta * ygeq[n]', 'beta * ((1-leak)*ygeq[n]+leak*ygeq[1])').replace('beta * xleq[n]', 'beta * ((1-leak)*xleq[n]+leak*xleq[N])')
Path('leak.c').write_text(s)
sp.run(['gcc','-O3','-march=native','-o','leak','leak.c','-lm'],check=True)
def work(j):
 a,l,t,seed=j
 out=sp.check_output(['./leak',str(a),'1',str(t),str(seed),'1000','.531',str(l)], text=True)
 Path(f'leak{a}-{l}-{seed}').write_text(out)
 print(a,l,seed, ' '.join(out.splitlines()[-3:])[:300],flush=True)
with ThreadPoolExecutor(5) as ex:
 list(ex.map(work,[(a,l,3000,seed) for a in [320,1280,5120,20480] for l in [.08] for seed in (1,2,3)]))

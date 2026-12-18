import subprocess as sp
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
s=Path('coevolve.c').read_text()
cases={'base':s,'next':s.replace('beta * ygeq[n]', 'beta * (ygeq[n]+0.08*P[n-1]/V)').replace('beta * xleq[n]', 'beta * (xleq[n]+0.08*H[n+1]/V)'), 'noimm':s.replace('immig = 1.0;', 'immig = 0.0;')}
for k,v in cases.items():
 Path(k+'.c').write_text(v)
 sp.run(['gcc','-O3','-march=native','-o',k,k+'.c','-lm'],check=True)
def work(j):
 k,a,seed=j
 out=sp.check_output(['./'+k,str(a),'1','3000',str(seed)],text=True)
 Path(f'{k}_{a}_{seed}.txt').write_text(out)
 print(k,a,seed,out.splitlines()[-3],flush=True)
with ThreadPoolExecutor(7) as ex:
 list(ex.map(work,[(k,a,seed) for a in [20480,5120,1280,320,80,20] for k in cases for seed in (1,2,3) if k!='noimm' or a in [320,20480,20]]))

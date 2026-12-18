from original.priced_relay import curve
import numpy as np
from scipy.optimize import brentq
import json
orig=json.load(open("analysis/relay.json"))
def ww(f,p):
    return curve(.8*np.array([1-f,f*(1-p),f*p]))
def probe(f,p):
 w=ww(f,p);return 2*w[2]/(3*w[1])-1,2*w[0]/w[1]-1
def fmono(A,p):
 return brentq(lambda f:A*(1-f)*ww(f,p)[1]-2,0.,1.)
for p in [0,.1,.25,.3,.4,.48,.5,.52,.55,.6,.65,.70,.75,.8,.85,1]:
 print("q",p,"f=1",ww(1,p).round(4),"g3,g1",np.round(probe(1,p),4))
for A in [20,80,320,5000]:
 row=orig['scenarios'][str(A)][1]
 x1,x2=row['densities']
 f=(x1+x2)/(1+x1+x2)
 pc=x2/(x1+x2)
 print('A',A,'min for coexist',pc,'before',row['next_invasion'])
 for p in [0,.1,.25,.5,.51,.525,.55,.56,.57,.58,.6,.65,.70,pc]:
  if p>pc: continue
  s=fmono(A,p)
  print('   ',p, 'f',round(s,5), np.round(probe(s,p),6))
 if row['next_invasion']>0: print('cross',brentq(lambda p:probe(fmono(A,p),p)[0],0,pc))

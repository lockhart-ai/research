from scipy.integrate import solve_ivp
import numpy as np,time
def run(S=620,s=4/31,N=24,T=1200,mu=2e-4,r=1.,par=True,kind='perfect',f=0.,chi=1.,joint=0.,u=2,seed=1,ts=2):
 a=time.time()
 i=np.arange(N+1); m=i+u; K=.5**np.maximum(0,i[None,:]-i[:,None])
 if kind=='blind':acc=.5**i
 else: acc=np.ones(N+1)
 if kind=='static': K[:]=1
 if kind=='hidden':K[:]=.5**i
 if kind=='floor':K=f+(1-f)*K
 base=S/(S/(u/s))
 def mut(t):
  return  np.r_[t[1:],0.]+np.r_[0.,t[:-1]]-2*t+np.r_[t[0],middle,t[-1]]
 middle=np.zeros(N-1)
 def rhs(t,Z):
  z=Z[0];x=Z[1:N+2];y=Z[N+2:]
  R=z+x.sum()
  P=S/(1+R)
  a=r+(1-r)*x/R if r!=1 else 1
  PH=P*(s+(1-s)*acc*a)
  bh=x*PH/m; by=.5*y*(K@x)/m
  dx=bh*(1-0)-x*(1+(K.T@y)/m)
  dy=by-y
  if joint:
   J=joint*x*P*(1-s)*a*(acc-.5**i)
   J[-1]=0
   dx+=np.r_[0.,J[:-1]]-J-J/m
  dx+=mu*mut(bh*m)/m
  dy+=mu*mut(by*m)/m
  dz=z*(P*s/u-1)
  return np.concatenate(([dz],dx,dy))
 X0=S/(u/s)-1
 Z=np.zeros(2*N+3)
 Z[0]=max(.1,X0-2*u)
 Z[1]=2*u if par else max(S/u-1,.1)
 Z[N+2]=max(0,min(u/s,S/(1+2*u))-u) if par else 0
 if kind=='naked':
  Z[:]=0; Z[0]=0.1; Z[1]=S/u-1; Z[N+2]=.1
 sol=solve_ivp(rhs,(0,T),Z,method='LSODA',rtol=2e-8,atol=1.e-12,t_eval=np.arange(0,T+1,ts))
 if sol.status<0: print('failure')
 z=sol.y[0];x=sol.y[1:N+2]; y=sol.y[N+2:]
 tm=sol.t;L=len(tm)//2
 qavg=i@x/(z+x.sum(axis=0))
 hh=np.max((x>.05)*i[:,None],axis=0)
 hf=np.max((x>.5)*i[:,None],axis=0)
 print(S,kind,r,mu,time.time()-a, 'neg',np.min(sol.y),'hh',np.mean(hh[-L:]),'hf',np.mean(hf[-L:]),'q',np.mean(qavg[-L:]),'z',np.mean(z[-L:]),'xc',np.mean(x.sum(0)[-L:]), 'y',np.mean(y.sum(0)[-L:]),'maxcyc',qavg[-L:].ptp() if hasattr(qavg,'ptp') else np.ptp(qavg[-L:]),'time', [tm[(hf>=v).nonzero()[0][0]] if max(hf)>=v else -1 for v in (1,3,6,8,10,12)],flush=True)
 print('hosts', x[:16,-L:].mean(1).round(3))
 print('paras', y[:16,-L:].mean(1).round(3))
 return tm,z,x,y
if __name__=='__main__':
 for kind in ['perfect','blind','static','naked','hidden','floor']:run(kind=kind,f=.08)
 for r in (.95,.75,.5,.2,0):run(r=r)
 for S in [18,26,60,120,240,400,540,2000]:run(S=S)

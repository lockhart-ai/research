import numpy as np
from scipy.optimize import root,brentq,least_squares
from scipy.integrate import solve_ivp
from functools import lru_cache
from scipy.special import entr
@lru_cache(None)
def setup(m):
 s=np.arange(2**m); return ((s[:,None]>>np.arange(m))&1), (2*s+1)%(2**m),(2*s)%(2**m),s
def calc(f):
 m=len(f); bits,n1,n0,s=setup(m)
 p=.1+.8*(bits@f)
 T=np.zeros((len(p),len(p)))
 T[n1,s]=p; T[n0,s]=1-p
 T-=np.eye(len(p)); T[-1,:]=1; v=np.zeros(len(p));v[-1]=1
 pi=np.linalg.solve(T,v)
 q=[]
 for j in range(1,m+1):
  a=pi.reshape(-1,2**j).sum(axis=0)
  b=(pi*p).reshape(-1,2**j).sum(axis=0)
  q.append(1-(entr(b)+entr(a-b)-entr(a)).sum()/np.log(2.))
 return np.array(q)
def residual(x,A,vals=False):
 f=np.r_[1,x]/(1+sum(x));w=calc(f);g=A*f[0]*w/np.arange(3,3*len(f)+1,3)-1
 return (f,w,g) if vals else g[:-1]
def J(x,A):
 def rhs(z):
  a=z[:-1]
  f,w,g=residual(a,A,True)
  return np.r_[a*((g[:-1]+1)*z[-1]/f[0]-1),1-z[-1]*(1+sum(a))]
 z=np.r_[x,1/(1+sum(x))]
 return np.array([(rhs(z+1e-6*d)-rhs(z-1e-6*d))/2e-6 for d in np.eye(len(z))]).T
if __name__=='__main__':
 for A in [50,80,160,320,640,1280,5000,50000,5e5,5e6]:
  x=np.array([])
  print('A',A)
  for k in range(1,6):
   r=least_squares(residual,np.r_[x,.1],bounds=(0.,np.inf),args=(A,),gtol=1e-12,ftol=1e-13,xtol=1e-13)
   x=r.x
   f,w,g=residual(x,A,True)
   print(k,'err %.2g'%np.max(abs(g[:-1])),x.round(5),w.round(4),'inv %.4f'%g[-1], 'Re',max(np.linalg.eigvals(J(x,A)).real).round(4))
   if g[-1]<0 or np.max(abs(g[:-1]))>1e-5:break

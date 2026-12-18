from relay1 import *
def ode(t,z,A):
 x=np.exp(z[:-1]); R=z[-1]
 w=calc(np.r_[1,x]/(1+x.sum()))
 return np.r_[A*R*w[:-1]/np.arange(1,len(x)+1)-1,1-R*(1+x.sum())]
for A in [20,80,320,5000]:
 z=np.array([1.])
 for i in range(1,5):
  z=np.insert(z,-1,np.log(1e-5))
  r=solve_ivp(ode,(0,500),z,method='LSODA',args=(A,),rtol=2e-10,atol=2e-12)
  z=r.y[:,-1];x=np.exp(z[:-1])
  f,w,g=residual(x,A,True)
  print(A, i,r.success,x,z[-1],np.max(abs(f[0]-z[-1])),w,g, 'E',w[-1]*len(w)-sum(w[:-1]),'P',x@np.arange(1,len(x)+1))
  if min(x)<1e-6:break

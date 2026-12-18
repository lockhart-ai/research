import numpy as np
from scipy.optimize import minimize
def community(kind,alpha,S,m0,c=1,n=255):
 t=np.arange(1.,n+1)
 H=t+1 if kind=='slow' else 2**t
 w=(1+t)**-alpha;w/=sum(w)
 b=np.arange(0,9)
 p=np.minimum(1,2**b[:,None]/H)
 m=m0+c*b
 def solve(k):
  v=p[:k+1]
  def func(x):
   h=1+x@v
   return x@m[:k+1]-S*w@np.log(h),m[:k+1]-S*v@(w/h)
  opt=minimize(func,np.zeros(k+1),jac=True,bounds=[(0,None)]*(k+1),method='L-BFGS-B',options={'ftol':1.e-14,'gtol':1.e-11})
  x=opt.x
  rate=S*p@(w/(1+x@v))-m
  return x,rate
 out=[]
 for k in range(9):
  x,rate=solve(k)
  if k<8: out.append(rate[k+1])
  if k<8 and rate[k+1]<1.e-7:break
 return k,x,out,solve(8)[0]
if __name__=='__main__':
 for a in [0,1,1.5,2]:
  for m in [.5,1,1.1,1.5,3]:
   for S in [20,100,1000,1e5]:
    k,x,v,y=community('slow',a,S,m)
    if max(x)<1e-4:continue
    print('a m S',a,m,S,'depth',k,'community',np.round(x,2),'gains',np.round(v,3),'glob',np.where(y>1.e-4)[0])

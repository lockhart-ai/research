import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
def H(x):return -x*np.log2(x)-(1-x)*np.log2(1-x)
def W(f):
 b=.8*f
 r=.1/(1-b)
 x=1-H(r)
 y=1-(1-r)*H(.1)-r*H(.1+b)
 return x,y
def ext(f):
 x,y=W(f)
 return 3*(2*y-x)
A=80
fr=brentq(lambda f:(1-f)*A*W(f)[0]-3,0,1)
fstar=brentq(lambda f:W(f)[1]-2*W(f)[0],0,1)
print('fr',fr,'star',fstar,'Acritical',3/((1-fstar)*W(fstar)[0]))
for f in [0, fr,fstar]:
 w3,w6=W(f); R=3/(A*w3)
 print(f,w3,w6,ext(f),'R',R,'x3',f/R,'x6',(1-f)/R-1,'invasion g6',w6/(2*w3)-1,'avail W via R', R*w6*A)
def deriv(t,z,rule='share'):
 x,y,R=z[:3]
 f=x/(1+x+y) if rule=='share' else x/(1+x) if rule=='alone' else z[3] if rule=='dynamic' else 0
 w3,w6=W(f); res=[x*(A*R*w3/3-1),y*(A*R*w6/6-1),1-R*(1+x+y)]
 if len(z)==4:res.append(x/(1+x+y)-f)
 return np.array(res)
for rule in ('share','alone','dynamic','null'):
 z=[fr/(1-fr),1e-6,1-fr] if rule!='null' else [A*W(0)[0]/3-1,1e-6,3/(A*W(0)[0])]
 if rule=='dynamic':z.append(fr)
 r=solve_ivp(deriv,[0,500],z,args=(rule,),method='LSODA',rtol=1e-10,atol=1e-13)
 z=r.y[:,-1]
 J=np.array([(deriv(0,z+1e-5*d,rule)-deriv(0,z-1e-5*d,rule))/2e-5 for d in np.eye(len(z))]).T
 print(rule,r.success,z,np.linalg.eigvals(J))

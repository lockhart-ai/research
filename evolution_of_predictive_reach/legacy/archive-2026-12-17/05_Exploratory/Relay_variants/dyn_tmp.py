import numpy as np
from original.priced_relay import curve
from scipy.integrate import solve_ivp
from scipy.optimize import root
def weights(x,c,policy):
    w=np.r_[1.,np.zeros(len(x))]
    for i,v in enumerate(x):
        if policy=='oldest':w[i+1]+=v
        elif policy=='uniform':w[1:i+2]+=v/(i+1)
        elif policy=='youngest':w[1]+=v
    return w*c/(1+sum(x))
def follow(A,c,policy,K=5):
    n=np.array([]);z0=n
    R=1
    u=[]
    for k in range(1,K+1):
        y=curve(weights(n,c,policy)); pr=A*R*y/k
        if pr[-1]<=1:
            print('stall', k,pr[-1]-1);break
        z0=np.r_[z0,np.log(1e-5)]
        def deriv(t,z):
            x=np.exp(z[:-1]);w=curve(weights(x,c,policy))
            return np.r_[A*z[-1]*w[:-1]/np.arange(1,k+1)-1,1-z[-1]*(1+x.sum())]
        result=solve_ivp(deriv,(0,2000),np.r_[z0,R],rtol=2e-9,atol=2e-11,method='LSODA')
        z0=result.y[:-1,-1];n=np.exp(z0)
        R=result.y[-1,-1]
        W=curve(weights(n,c,policy))
        print('A',A,'c',c,policy, k,np.round(n,4), 'R',round(R,6),'W',W.round(5),'g',(A*R*W/np.arange(1,k+2)-1).round(5))
        u.append(W)
for a,p in ((320,.5),(320,.8),(5000,.5),(320,.4),(320,.6),(5000,.25)):
 follow(a,p,'uniform')
follow(320,.8,'oldest')

"""Private arithmetic cross-check. Recompute from amplitudes and covariance matrices."""
import numpy as np
from scipy.optimize import minimize, minimize_scalar,brentq
from math import log,sqrt
def a(ctrl):
    xs=np.array([s-0.6*(coin if ctrl==0 else np.sign(s) if ctrl==1 else 0) for s in (-3,-1,1,3) for coin in (-1,1)])
    y=xs.clip(-.6,.6)
    whi=np.mean(2*y*xs-y**2)
    us=np.sign(xs)*.6
    wsign=np.mean(2*us*xs-us**2)
    if ctrl==2: return whi,wsign,0
    def dual(u):
        delta=(xs-u)**2-(xs-y)**2
        return np.mean(np.where(abs(xs)<0.6,3.8,2)*np.exp(-delta/.06))
    xx=np.linspace(0,0.6,10001)
    dx=.6/10000
    test=np.max(np.mean(np.where(abs(xs[:,None])<.6,3.8,2)*np.exp(-((xs[:,None]-xx)**2-(xs[:,None]-y[:,None])**2)/.06),axis=0))
    # all derivatives of these weighted terms are <= 8.4/.06 times their value. refine for bound near 1.
    if test*np.exp(.5*dx*8.4/.06)>1:
        xx=np.linspace(0,0.6,60001)
        dx=.6/60000
        test=np.max(np.mean(np.where(abs(xs[:,None])<.6,3.8,2)*np.exp(-((xs[:,None]-xx)**2-(xs[:,None]-y[:,None])**2)/.06),axis=0))
    assert test*np.exp(.5*dx*8.4/.06)<1
    lb=.06*np.mean(abs(xs)<.6)*log(1.9)
    print('max envelope, adjusted bound',test,test*np.exp(.5*dx*8.4/.06))
    return whi,wsign,lb

def b(ctrl,other):
    # build linear transform on iid source variables, evaluate spectrum numerically
    out=[]
    for sign in [1,-1]:
        c=np.array([[1,0],{0:(1/3,-1/sqrt(18)),1:(1/6,-1/6),2:(1/3,0)}[ctrl]])
        M=np.diag([1,sqrt(other)])@np.array([[1,sign],[1,-sign]])@c/sqrt(2)
        out.extend(np.linalg.eigvalsh(M@M.T))
    v=np.repeat(np.array(out),2)
    def best(n):
        def minus(r): return -.9*np.dot(v,(1-np.exp2(-2*r)))
        res=minimize(minus,[n/8]*8,method='SLSQP',bounds=[(0,n)]*8,constraints=[{'type':'eq','fun':lambda r:sum(r)-n}],tol=1e-12)
        assert res.success
        return -res.fun
    hi=best(4); lo=best(2)
    return hi,lo,hi-lo
print('A H, L feasible, gap lower bound')
for c in range(3):print(c,a(c))
print('B H, L, gap')
for f in [0,.1,.125,1]:
 for c in range(3):print(f,c,b(c,f))
for c in [0,2]:
 print('crosses',brentq(lambda f:b(1,f)[2]-b(c,f)[2],0,1))

import numpy as np
from math import log,exp
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve
from scipy.optimize import minimize_scalar
e=0.05
d=0.05
h=lambda p:-p*log(p)-(1-p)*log(1-p)
q=log(2)-h(e+d-2*e*d)
m=log(2)-h(e)
def getladder(delta,K=512,relax=8):
    # initial pair of mismatch before and after signal flip
    x=np.array([0,1])
    f=e+delta-2*e*delta
    l=np.exp(-relax)
    ps=np.linspace(f,e,K+1)
    gaps=np.log((1-ps)/ps)
    E=lambda err:-np.log(np.array([1-err,err]))
    T=np.array([[1-delta,delta],[delta,1-delta]])
    u=T*np.array([[1-e],[e]])
    w=E(f)[None,:]-E(e)[:,None]
    p,a,b=[r.sum(axis=0) for r in [u,w*u,w*w*u]]
    for j in range(K):
        diff=E(ps[j+1])-E(ps[j])
        b+=2*a*diff+p*diff**2
        a+=p*diff
        v=np.array([1-ps[j+1],ps[j+1]])
        T=(1-l)*np.outer(np.ones(2),v)+l*np.eye(2)
        p,a,b=p@T,a@T,b@T
    return a.sum(),b.sum()-a.sum()**2,p[1],np.sum(p*np.log(p/[1-e,e]))
def slow(eta=.5,N=200,a=.01,lam=.0025,gamma=300.,AR=q*100,chi=.8):
    ER=chi*AR
    Eth=.6*ER
    AG=.5*ER
    n=np.arange(N+1,dtype=int)
    u=2*n
    v=2*n+1
    edges={}
    edges['return']=(u,v,a*n,a*n*exp(-(AR-ER)))
    edges['build']=(v[:-1],u[1:],gamma*eta*(1.-n[:-1]/N),gamma*eta*n[1:]/N*exp(-(ER-Eth)))
    edges['failed']=(v,u,gamma*eta*n/N,gamma*eta*n/N*exp(-ER))
    edges['copy']=(v,u,gamma*(1-eta)*np.ones(N+1),gamma*(1-eta)*np.ones(N+1)*exp(-(ER-AG)))
    for idx,z in enumerate([u,v]):
        edges['loss%d'%idx]=(z[1:],z[:-1],lam*n[1:],lam*(N-n[:-1])*exp(-Eth))
    i,j,f,r=map(np.concatenate,zip(*edges.values()))
    D=2*N+2
    # sparse stationarity equation with one fixed weight, then normalize
    M=coo_matrix((np.r_[f,r,-f,-r],(np.r_[j,i,i,j],np.r_[i,j,i,j])),shape=(D,D)).tocsc()
    fix=int(2*np.clip(round(N*(1.-lam/max(1e-15,a*eta))),0,N))
    mask=np.arange(D)!=fix
    p=np.ones(D)
    p[mask]=spsolve(-M[mask,:][:,mask],M[mask,fix].toarray().ravel())
    p/=p.sum()
    J={k:p[i]@f-p[j]@r for k,(i,j,f,r) in edges.items()}
    return dict(n=(p[u]+p[v])@n,copy=J['copy']*AG,entropy=AR*J['return']-J['copy']*AG,pempty=p[0],J=J,resid=max(abs(M@p)),pr1=sum(p[v]))
if __name__=='__main__':
    print('q,m',q,m)
    print(getladder(.05),getladder(.5))
    print('ref',slow())
    for R in [2.25,4,6.25,9,16]:
        opt=minimize_scalar(lambda eta:-slow(eta,lam=.01/R)['copy'],method='bounded',bounds=(0,1),options={'xatol':1e-11})
        print(R,opt.x,-opt.fun,opt.x-1/np.sqrt(R))
    print('no return',slow(a=0))
    ER=.8*100*q
    print('therm',.5*np.exp(-.6*ER),'reverse copy',150*np.exp(-.5*ER),'ratio',.5*150*np.exp(-.5*ER)/(.5*np.exp(-.6*ER)))

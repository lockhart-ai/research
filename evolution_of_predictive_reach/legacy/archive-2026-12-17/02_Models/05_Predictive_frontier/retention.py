"""Marked descendants in the frozen reference environment on page 6.

This diagnostic uses the deterministic generator of member numbers with
heritable states. It does not assign genealogies to pooled work tickets.
The first passage calculation kills a tag on its first lower matched state.
"""
import csv
import sys
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import expm_multiply
from analysis import profiles,kernel


def lineage(mode,start=6,eta=.0006,loss=.009,cap=20,sigma=.001,T=100):
    _,P,_,_,y=profiles(cap=cap)
    L=kernel(cap).T@y
    s=2/15.5
    states=[(n,j) for n in range(cap+1) for j in range(cap+1)]
    lookup={v:i for i,v in enumerate(states)}
    rows=[];cols=[];data=[]
    for i,(n,j) in enumerate(states):
        m=2+(n+j)/2
        gain=P*(s+(1-s)*2.**(-max(0,n-j)))
        div=P*(1-s)*(2.**(-max(0,n-j))-2.**(-n))
        u=eta*div
        if mode=='together':
            moves=[(1,1,u),(-1,-1,loss)]
        elif mode in ['separate','neutral']:
            moves=[(0,1,u),(1,0,u),(0,-1,loss),(-1,0,loss)]
        else:raise ValueError(mode)
        rate=paid=0.
        for a,b,r in moves:
            if (n+a,j+b) not in lookup:continue
            rate+=r
            paid+=max(a+b,0)*r*.5
            rows.append(lookup[n+a,j+b]);cols.append(i);data.append(r)
        # A descendant that becomes solitary leaves the tagged reproducing
        # lineage. The neutral reference sets the local growth term to zero.
        g=(1-sigma)*(gain-paid)/m-1-L[n]/m if mode!='neutral' else 0.
        rows.append(i);cols.append(i);data.append(g-rate)
    A=coo_matrix((data,(rows,cols)),shape=(len(states),)*2).tocsr()
    n,j=np.array(states).T
    ok=~((n==j)&(n<start))
    a=np.zeros(len(states));a[lookup[start,start]]=1
    test=A[ok,:][:,ok]
    history=[]
    t=np.arange(0,T+1,25)
    full=expm_multiply(A,a,start=0,stop=T,num=len(t))
    safe=expm_multiply(test,a[ok],start=0,stop=T,num=len(t))
    for time,u,v in zip(t,full,safe):
        tot=u.sum()
        out=dict(mode=mode,start=start,time=time,number=tot,
                 ever_lower=1-v.sum()/tot,
                 lower_now=u[(n==j)&(n<start)].sum()/tot,
                 fewer_bits=u[np.minimum(n,j)<start].sum()/tot,
                 intact=u[lookup[start,start]]/tot,
                 mismatch=u[(n!=j)].sum()/tot)
        if out['ever_lower'] < out['lower_now']-1e-10: raise ArithmeticError('passage')
        if mode=='neutral' and abs(tot-1)>1e-9:raise ArithmeticError('mass')
        history.append(out)
    return history


if __name__=='__main__':
    rows=[row for n in (2,4,6,8,10,12) for mode in ('separate','neutral','together') for row in lineage(mode,n)]
    writer=csv.DictWriter(sys.stdout,fieldnames=list(rows[0]),lineterminator='\n')
    writer.writeheader();writer.writerows(rows)

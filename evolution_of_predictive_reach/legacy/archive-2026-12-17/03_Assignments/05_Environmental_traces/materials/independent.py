"""Separate audit using 0/1 coordinates, backward polynomials and rational arithmetic.

No forward moment recursion from trace.py is used here. The probability
operators remain rational until the final logarithm. Intended for small tests.
"""
from fractions import Fraction as Q
from itertools import product
from math import comb, log2


def add(*polys):
    d={}
    for p in polys:
        for ij,val in p.items():
            d[ij]=d.get(ij,0)+val
    return {ij:val for ij,val in d.items() if val}

def mul(p,r):
    d={}
    for (i,j),u in p.items():
        for (k,h),v in r.items():
            ij=(min(1,i+k),j+h)   # x is zero or one
            d[ij]=d.get(ij,0)+u*v
    return {ij:val for ij,val in d.items() if val}


def solve(M):
    n=len(M)
    for i in range(n):
        k=next(k for k in range(i,n) if M[k][i])
        M[k],M[i]=M[i],M[k]
        v=M[i][i]
        M[i]=[w/v for w in M[i]]
        for k in range(n):
            if k!=i and M[k][i]:
                f=M[k][i]
                M[k]=[a-f*b for a,b in zip(M[k],M[i])]
    return [r[-1] for r in M]


def audit(n,s,k,j):
    """Independent stationary probability of each joint cell and information."""
    n,s=Q(str(n)),Q(str(s))
    # p=(.1 + .8/(1+n) * (x+n*(1-u))), where u is fraction on plus lane.
    e=Q(4,5)/(1+n)
    p={(0,0):Q(1,10)+n*e,(1,0):e,(0,1):-n*e}
    z=add({(0,0):1},{ij:-v for ij,v in p.items()})
    def back(poly):
        # T f(x,u)=(1-p) f(0,su) + p f(1,su+1-s)
        f0={(0,h):c*s**h for (i,h),c in poly.items() if i==0}
        f1={}
        for (i,h),c in poly.items():
            for u in range(h+1):
                f1[0,u]=f1.get((0,u),0)+c*comb(h,u)*s**u*(1-s)**(h-u)
        return add(mul(z,f0),mul(p,f1))
    span=k+j+1
    basis=[(0,u) for u in range(span+1)]+[(1,u) for u in range(span)]
    rows=[[Q(index==0) for index in range(len(basis))]+[Q(1)]]
    for key in basis[1:]:
        h=back({key:Q(1)})
        assert set(h)<=set(basis)
        rows.append([Q(b==key)-h.get(b,0) for b in basis]+[Q(0)])
    mu=dict(zip(basis,solve(rows)))
    select=[{(0,0):Q(1),(1,0):Q(-1)},{(1,0):Q(1)}]
    values=[]
    for word in product((0,1),repeat=k):
        cells=[]
        for count in range(j+1):
            pr={(0,count+r):Q(comb(j,count)*comb(j-count,r)*(-1)**r)
                for r in range(j-count+1)}
            pair=[]
            for chance in (z,p):
                obs=mul(mul(chance,pr),select[word[-1]])
                for bit in reversed(word[:-1]):
                    obs=mul(back(obs),select[bit])
                pair.append(sum(mu[key]*v for key,v in obs.items()))
            assert min(pair)>=0
            cells.append(pair)
        values.append(cells)
    assert sum(sum(pair) for row in values for pair in row)==1
    information=sum(float(prob)*log2(float(2*prob/sum(pair)))
                    for row in values for pair in row for prob in pair if prob)
    return information,values

if __name__=="__main__":
    for n,s,A in [(1.40661704,.5,320),(1.45413283,.5,320),
                  (6.47217614,.89,5000),(7.20210047,.89,5000)]:
        w=[audit(n,s,k,1)[0] for k in (1,2,3)]
        print("n,s",n,s,"W",w,"rates",[(A*v/(1+n)-.1)/k-1 for k,v in enumerate(w,1)])

"""A washed mark, one binary choice, and the single rival resource of the priced relay.

Numbers here are hypotheses and contrasts, not fits. Read README.md for the clock,
intervention, information sets, overheads and limits of the calculation.
"""
from __future__ import annotations
from functools import lru_cache
from math import comb
import os
for var in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ[var] = "1"
import numpy as np
from scipy.integrate import solve_ivp
from source import priced_relay

COPY = .8
BASE = .05       # common cost per member per ecological time
READ = .05       # each independent contact, current tick only
SEED = 1e-5
WINDOW = np.arange(401, 501)
FLOOR = .5
KMAX = 4

def bits(t):
    """KL in bits against the fair marginal, given the conditional signed mean t."""
    return .5*((1+t)*np.log1p(t)+(1-t)*np.log1p(-t))/np.log(2.)
B = float(bits(COPY))


@lru_cache(maxsize=512)
def shift(s, m):
    """Pascal transform of moments under z -> s*z+(1-s)*y' with y'=+/-1."""
    T = np.array([[comb(i,h)*s**h*(1-s)**(i-h) if h<=i else 0.
                   for h in range(m+1)] for i in range(m+1)])
    signs = (-1.)**np.arange(m+1)
    return T, T*signs[None,:]*signs[:,None]


def moments(a, b, s, m):
    """Stationary M_i=E[Z^i] and L_i=E[Y Z^i], up to even degree m.

    L_m=0 by reflection. At even i, stationarity of Z'^i and Y' Z'^(i-1)
    gives two simultaneous equations for M_i and L_(i-1). A term with odd
    old exponent h has coefficient a*L_h+b*M_(h+1), otherwise M_h.
    """
    T, _ = shift(s, m)
    M, L = np.zeros(m+1), np.zeros(m+1)
    M[0] = 1.
    values = M.copy()
    for i in range(2,m+1,2):
        c = T[i,:i-1] @ values[:i-1]
        d = T[i-1,:i-1] @ values[:i-1]
        u, v = T[i,i-1], T[i-1,i-1]
        aa, ab = 1-T[i,i]-b*u, -a*u
        ba, bb = -b*v, 1-a*v
        det = aa*bb-ab*ba
        M[i], L[i-1] = (c*bb-d*ab)/det, (aa*d-ba*c)/det
        values[i], values[i-1] = M[i], a*L[i-1]+b*M[i]
    return M,L


@lru_cache(None)
def contact_table(j):
    """Bernstein probabilities P(h plus marks in j draws|z), in powers of z."""
    T = np.zeros((j+1,j+1))
    for h in range(j+1):
        for u in range(h+1):
            for v in range(j-h+1):
                T[u+v,h] += comb(j,h)*comb(h,u)*comb(j-h,v)*(-1)**v/2**j
    return T


@lru_cache(None)
def contact_design(contacts):
    # All count sensors can be evaluated in one small matrix product.
    blocks = [np.pad(contact_table(j),((0,max(contacts)-j),(0,0))) for j in contacts]
    ix = np.cumsum([0]+[j+1 for j in contacts])
    return np.hstack(blocks),ix


def measure(n, s, contacts=(1,), depth=4, mode="live", details=False):
    """Row k-1 gives information for k most recent symbols + fresh cue count.

    mode 'donor' uses one independent coherent field EACH tick. Reader and
    mover still take independent samples of the same field. 'follow' changes
    only the sign of the response. 'background' removes the mark from choice.
    """
    if (n<0 or not 0<=s<1 or mode not in ("live","follow","donor","background")
            or not 1<=depth<=4 or any(j<0 or j>8 for j in contacts)):
        raise ValueError("out of range")
    if mode == "background":
        n = 0.
    a = COPY/(1+n)
    b = (1 if mode=="follow" else -1)*a*n
    # Total degree of a joint word of k outcomes, one target and j contacts
    # is <= k+1+j. Odd stationary moments of total odd degree vanish.
    m = (depth+1+max(contacts))//2*2
    M,L = moments(a,b,s,m)
    T,U = shift(s,m)
    # Each row is P(word) times the current field moments for that word.
    P = np.stack([M-L, M+L])*.5
    if mode == "donor":
        P[:] = M*.5
    val = np.zeros((depth,len(contacts)))
    cells = []
    for k in range(1,depth+1):
        y = np.tile([-1.,1.],len(P)//2)
        F = a*y[:,None]*P[:,:-1]+b*P[:,1:]
        C,ix = contact_design(tuple(contacts))
        p = P[:,:C.shape[0]] @ C
        d = F[:,:C.shape[0]] @ C
        # Some count cells at s=0 are impossible. Null cells contribute zero.
        valid = p > 2e-16
        t = np.divide(d,p,out=np.zeros_like(p),where=valid)
        if details:
            assert np.min(p)>-2e-13
            assert np.max(np.abs(d)-COPY*p)<2e-13
            level = []
            for u,v in zip(ix,ix[1:]):
                assert abs(np.sum(p[:,u:v])-1)<2e-12
                assert abs(np.sum(d[:,u:v]))<2e-12
                level.append((p[:,u:v],d[:,u:v]))
            cells.append(level)
        sums = np.sum(p*bits(np.clip(t,-COPY,COPY)),axis=0)
        val[k-1] = np.add.reduceat(sums, ix[:-1])
        if k == depth:
            break
        # Joint masses conditional on appended y'=-1 or +1; after forming
        # this word the new field is either shifted locally or freshly drawn.
        m0 = F.shape[1]
        X = np.empty((2*len(P),m0))
        if mode == "donor":
            X[::2] = (P[:,:1]-F[:,:1])*.5*M[None,:m0]
            X[1::2] = (P[:,:1]+F[:,:1])*.5*M[None,:m0]
        else:
            X[::2] = ((P[:,:-1]-F)*.5) @ U[:m0,:m0].T
            X[1::2] = ((P[:,:-1]+F)*.5) @ T[:m0,:m0].T
        P = X
    return (val,cells) if details else val


def one(n,s,mode="live"):
    """Closed form for depth one, one contact. Useful for the scan."""
    a = COPY/(1+n)
    b = (-1 if mode!="follow" else 1)*a*n
    q = 1-s
    # V=(2*C-q)/(1+s), C=q+s*(a*C+b*V).
    C = q*(1-s*b/(1+s))/(1-s*a-2*s*b/(1+s))
    V = (2*C-q)/(1+s)
    if mode=="donor":
        C = 0.
    r = a+b*C
    f = a*C+b*V
    same, diff = 1+C, 1-C
    return .5*(same*bits((r+f)/same)+(diff*bits((r-f)/diff) if diff>1e-14 else 0.))


def public_bounds(n,s):
    """Exact field + latest outcome, with an analytic truncation bound."""
    a,b = COPY/(1+n), -COPY*n/(1+n)
    m = 80
    M,L = moments(a,b,s,m)
    total = 0.
    for i in range(2,m+1,2):
        mean = sum(comb(i,h)*a**(i-h)*b**h*(M[h] if h%2==0 else L[h])
                   for h in range(i+1))
        total += mean/(i*(i-1))
    rem = COPY**(m+2)/((m+2)*(m+1)*(1-COPY**2))
    return np.array([total,total+rem])/np.log(2.)


def run(A=320, s=.5, contacts=(1,), mode="live", cut=None, order=(1,2,3,4),
        base=BASE, price=READ, method="LSODA", sample=True):
    """Segmented ecological integration; never drop a lineage on rounding.

    cut=0 fixes the pristine law; a positive cut fixes the full law following
    that segment. 'relay' reproduces the original rule, with base=price=0
    in the baseline. When contacts is a tuple of alternatives, split each
    incoming depth's total seed equally. Densities use depth-major ordering.
    """
    count = len(contacts)
    depths = np.repeat(np.arange(1,5),count)
    overhead = base+price*np.tile(contacts,4)
    logs = np.full(len(depths),-np.inf)
    lr = 0.
    fixed = np.full(len(depths),B) if cut==0 else None
    def scores(x, depth=4):
        if fixed is not None:
            return fixed[:depth*count]
        if mode=="relay":
            assert count==1
            m = np.flatnonzero(x)
            if not len(m):
                return np.full(depth,B)
            w = priced_relay.relay(x[:m[-1]+1])
            return np.pad(w,(0,max(0,depth-len(w))),mode="edge")[:depth]
        if mode=="background":
            return np.full(depth*count,B)
        n = x.sum()
        if depth==1 and contacts==(1,):
            return np.array([one(n,s,mode)])
        return measure(n,s,contacts,depth,mode).ravel()
    result = []
    for stage,k in enumerate(order,1):
        new = depths==k
        if np.any(np.isfinite(logs[new])):
            raise ValueError("introduce each depth only once")
        before = (A*np.exp(lr)*scores(np.exp(logs))-overhead)/depths-1.
        logs[new] = np.log(SEED/count)
        active = np.flatnonzero(np.isfinite(logs))
        m = int(depths[active[-1]])
        def unpack(z):
            x = np.zeros(len(depths))
            x[active] = np.exp(z[:-1])
            return x, np.exp(z[-1])
        def rhs(t,z):
            x,r = unpack(z)
            v = np.empty_like(z)
            v[:-1] = (A*r*scores(x,m)[active]-overhead[active])/depths[active]-1
            v[-1] = 1/r-1-x.sum()
            return v
        start = np.append(logs[active], lr)
        sol = solve_ivp(rhs,(0,500),start,method=method,
                        t_eval=WINDOW,rtol=3e-9,atol=3e-11)
        if not sol.success:
            raise ArithmeticError(sol.message)
        logs[active],lr = sol.y[:-1,-1],sol.y[-1,-1]
        X = np.zeros((len(WINDOW),len(depths)))
        X[:,active] = np.exp(sol.y[:-1,:].T)
        x,r = unpack(sol.y[:,-1])
        w = scores(x)
        sustained = np.flatnonzero(np.min(X,axis=0)>=FLOOR)
        chosen = sustained[np.argmax(w[sustained])] if len(sustained) else None
        row = dict(probe=k,x=x,N=x.sum(),R=r, W=w, 
                   g=(A*r*w-overhead)/depths-1, prior=before[new],
                   sustained=[(int(depths[i]),int(contacts[i%count])) for i in sustained],
                   frontier=None if chosen is None else w[chosen],
                   min_x=X.min(axis=0),max_x=X.max(axis=0),
                   gross=A*r*(x@w),ops=overhead@x,slots=depths@x,
                   resource_slack=1-r*(1+x.sum()))
        if sample and chosen is not None:
            tail = [scores(xx)[chosen] for xx in X]
            row.update(min_bits=min(tail),max_bits=max(tail))
        result.append(row)
        if cut==stage:
            fixed=w.copy()
    return result

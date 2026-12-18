"""Numerical companion to the reach of predictive information.

python prediction_limits.py
python prediction_limits.py --plots PATH

Requires Python 3.10+, numpy and scipy. Optional figures use matplotlib.
These are synthetic parameters and analytic examples, not empirical data.
The continuous slow dynamics is a payoff gradient. It does not simulate
the spontaneous assembly of the physical control apparatus.
"""
import argparse
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq, minimize_scalar, minimize
from scipy.special import entr
from scipy.linalg import expm
from scipy.constants import c, G, hbar

LN=np.log(2.)
def h2(p):
    return (entr(p)+entr(1-p))/LN

def tracking(j=1., r=1., gamma=4., lag=.25):
    # state energy in kBT, time in seconds, precommitted port A = sensor m
    z=np.tanh(j)
    C=gamma*z/(gamma+2*r)
    p=(1+C*np.exp(-2*r*lag))/2
    return C,p,1-h2(p),2*r*j*C

def sensor_test():
    states=np.array([(-1,-1),(-1,1),(1,-1),(1,1)])
    x,m=states.T
    for j in [-.6,0,.01,.1,1.,2.,3.]:
        for r,g,t in [(.3,.9,.8),(1.,4.,.25),(3.,1.,1.)]:
            Q=np.zeros((4,4))
            for k in range(4):
                Q[k,k^2]=r
                Q[k,k^1]=g*(1-x[k]*m[k]*np.tanh(j))/2
            Q-=np.diag(Q.sum(axis=1))
            B=Q.T.copy()
            B[-1]=1.
            pi=np.linalg.solve(B,[0,0,0,1])
            C,p,I,power=tracking(j,r,g,t)
            measured=pi@(m*(expm(Q*t)@x))
            heat_to_system=np.sum(pi*Q[np.arange(4),np.arange(4)^1]*(2*j*m*x))
            assert np.allclose(pi@Q,0)
            assert np.allclose([pi@(x*m),measured,heat_to_system],[C,2*p-1,-power],atol=2e-12)
    print('thermal switch, direct generator and energy checks passed')
    print('at J/kBT = 1, correlation, accuracy, bits, switching power',tracking())
    def balance(j):
        _,p,_,pdrive=tracking(j)
        return 20*p-10.5-1-pdrive
    print('net at J/kBT = 1',balance(1))
    print('viability interval endpoints',brentq(balance,0,1),brentq(balance,1,4))
    print('information floor without drive charge',1-h2(.575))

def spectrum(n,lag,rate=1.):
    # Fixed end chain. rate = spring constant divided by friction.
    j=np.arange(1,n+1)
    decay=4*rate*np.sin(np.pi*j/(2*(n+1)))**2
    return np.exp(-decay*lag)

def modal(rho,theta):
    # outputs for the optimal independent Gaussian meters, all in bits
    # except net work per cycle, which is in k_B T_hot.
    q=rho**2
    r=np.maximum(np.log2(np.maximum(q,theta)/theta)/2,0.)
    v=np.maximum(q-theta,0.)
    return r,-.5*np.log2(1-v),v/2-theta*LN*r

def work(a,b,rho,theta):
    return (np.sum(b*rho*a-.5*b*b,axis=-1)
        +.5*theta*np.log1p(-np.sum(a*a,axis=-1)))

def evolve(rho,theta,starts,stop=240,frames=61):
    n=len(rho)
    def rhs(t,flat):
        z=flat.reshape(starts.shape)
        a,b=z[:,:n],z[:,n:]
        v=1-np.sum(a*a,axis=1,keepdims=True)
        if np.min(v)<=0:raise ArithmeticError('meter variance')
        return np.c_[b*rho-theta*a/v,a*rho-b].ravel()
    sol=solve_ivp(rhs,(0.,stop),starts.ravel(),rtol=2e-9,atol=1e-11,
                  t_eval=np.linspace(0,stop,frames),max_step=.5)
    assert sol.success
    z=sol.y.T.reshape((frames,)+starts.shape)
    a,b=z[:,:,:n],z[:,:,n:]
    return sol.t,a,b,work(a,b,rho,theta)

def quench_cost(a2,b2,theta,steps):
    # finite staircase with COMPLETE relaxation between changes and free locks
    s=np.arange(1,steps+1)/steps
    v1=1-s*s*a2
    v0=1-(s-1/steps)**2*a2
    cold=.5*theta*np.sum((v0+a2/steps**2)/v1-1)
    hotreturn=.5*b2/steps
    return cold+hotreturn

def solve_checks(rng):
    n=32
    K=2*np.eye(n)-np.eye(n,k=1)-np.eye(n,k=-1)
    assert np.allclose(np.linalg.eigvalsh(K),-np.log(spectrum(n,1.)))
    theta=.5
    for t in [1,4,16,64]:
        rho=spectrum(n,t)
        R,I,V=modal(rho,theta)
        print(f'delay {t:2d} / active {sum(R>0):2d} / stored {R.sum():.6f} / predictive {I.sum():.6f} / net {V.sum():.6f}')
        assert np.all((V>=-1.e-12) & (I<=R+1.e-12))
        assert np.max(V-(1-theta)*LN*I)<1.e-12
        for i,q in enumerate(rho*rho):
            def objective(r):return .5*q*(1-2**(-2*r))-theta*LN*r
            fit=minimize_scalar(lambda z:-objective(z),bounds=(0,8),method='bounded',
                                options={'xatol':1.e-12})
            assert abs(max(0.,-fit.fun)-V[i])<1.e-9
    rho=spectrum(n,4.)
    r,i,w=modal(rho,theta)
    print('first 6 squared correlations',np.round(rho[:6]**2,6))
    print('single best net',w[0],'nonzero meter coefficients',np.sqrt(1-2**(-2*r[:3])))
    a2=1-theta/rho[0]**2
    b2=a2*rho[0]**2
    for k in [1,2,4,8,16,64,256,1024]:
        net=b2/2-quench_cost(a2,b2,theta,k)
        assert net<w[0]
        print(f'{k:4d} equilibrated steps per ramp, net at ideal settings {net:.7f}')
    # Direct sample of work, including both mean-zero release and cold writing.
    # 300,000 independent stationary trials for all three active modes.
    D=2**(-2*r[r>0])
    a=np.sqrt(1-D)
    b=a*rho[:len(a)]
    v=0.
    for _ in range(30):
        x,z,mnoise=rng.normal(size=(3,10000,len(a)))
        m=a*x+np.sqrt(D)*mnoise
        y=rho[:len(a)]*x+np.sqrt(1-rho[:len(a)]**2)*z
        trial=b*m*y-.5*(b*m)**2-theta*(.5*(m*m-mnoise*mnoise)-.5*np.log(D))
        v+=np.sum(trial)
    print('sample mean work over 300000 trials',v/300000)
    assert abs(v/300000-sum(w))<.005

def adaptation_checks():
    rng=np.random.default_rng(6102)
    n=32; rho=spectrum(n,4); theta=.5
    initial=rng.normal(0,.005,(64,2*n))
    results=evolve(rho,theta,initial,stop=240,frames=241)
    time,a,b,net=results
    opt=modal(rho,theta)[2][0]
    assert np.min(np.diff(net,axis=0))>-1.e-9
    success=np.sum(np.abs(net[-1]-opt)<1e-7)
    print('joint gradient ascent within 1e-7 of optimum',success,'of',len(initial))
    print('max final work gap',np.max(np.abs(opt-net[-1])))
    assert success==64
    # The two maps evolve separately. These instructions test that the gradient
    # in the script agrees with derivatives of the work, without analytic alignment.
    a0,b0=initial[0,:n],initial[0,n:]
    w0=work(a0,b0,rho,theta)
    for _ in range(20):
        da,db=rng.normal(size=(2,n))
        approx=(work(a0+1e-6*da,b0+1e-6*db,rho,theta)
                -work(a0-1e-6*da,b0-1e-6*db,rho,theta))/2e-6
        analytic=da@(rho*b0-theta*a0/(1-a0@a0))+db@(rho*a0-b0)
        assert abs(approx-analytic)<1.e-8
    assert np.allclose(work(np.zeros(n),np.zeros(n),rho,theta),0)
    _,u,v,cold=evolve(rho,1.,initial,stop=1024,frames=3)
    print('equal-temperature control, largest absolute final work',np.max(abs(cold[-1])))
    assert np.max(abs(cold[-1]))<1.e-10
    return results

def scales():
    length=(hbar*G/c**3)**.5
    R=1.
    hole_mass=c**2*R/(2*G)
    cap=np.pi*R**2/(length**2*LN)
    # illustrative photon gas with E=1 joule, radius=1 m, negligible gravity
    E=1.; V=4*np.pi*R**3/3
    photons=4/(3*LN)*(np.pi**2*V/(15*(hbar*c)**3))**.25*E**.75
    print('one metre hole: mass (kg), entropy in bits',hole_mass,cap)
    print('ideal photon example, mean energy 1 J, radius 1 m, bits',photons)
    print('at one mixing time, fraction of record retained',1-h2((1-np.exp(-1))/2))

def local_trials():
    n=32
    L=2*np.eye(n)-np.eye(n,k=1)-np.eye(n,k=-1)
    cov=np.linalg.inv(L)
    lag=4.
    auto=np.diag(expm(-lag*L)@cov)/np.diag(cov)
    val,rot=np.linalg.eigh(L)
    v=rot/(np.sqrt(val)[None,:]*np.sqrt(np.diag(cov))[:,None])
    rho=spectrum(n,lag)
    assert np.allclose((v*v)@rho,auto) and np.allclose(np.sum(v*v,axis=1),1.)
    u=.1
    gross=u*u*(auto-.5)
    ideal=gross+.25*np.log(1-u*u)
    assert np.allclose(ideal,work(u*v,u*v,rho,.5))
    assert max(work(u*v,u*v,rho,1))<0 and max(work(u*v,u*v,rho*0,.5))<0
    assert np.array_equal(np.where(ideal>0)[0]+1,np.arange(6,28))
    print('profitable sites',np.where(ideal>0)[0]+1,'largest net',max(ideal))
    for k in [1,4,8,16,32,64]:
        finite=gross-quench_cost(u*u,u*u,.5,k)
        print('ramp steps',k,'profitable sites',sum(finite>0),'best',max(finite))
    assert np.max(abs(work(v[0]*0,v[0]*0,rho,.5)))==0.
    return auto,ideal,gross-quench_cost(u*u,u*u,.5,8)

def gradient_field(supply=100.,alpha=1.5,fidelity=1.,base=1.1,cost=1.):
    """Horizon t=1,..,255, with the object at (1+t) times the cue.
    Each class has one unit-width window per opportunity. A fraction
    1-fidelity of the cues are decoupled after writing. No refresh.
    """
    d=np.arange(2.,257.)
    w=d**(-alpha)
    w/=w.sum()
    labels=np.arange(9)
    conditional=np.minimum(1.,2.**labels[:,None]/d)
    return supply*w,fidelity*conditional+(1-fidelity)/d,base+cost*labels

def equilibrate(field,k):
    """Solve the convex potential and independently check the growth rates."""
    S,P,m=field
    A=P[:k+1]
    def objective(x):
        loads=x@A
        return x@m[:k+1]-S@np.log1p(loads),m[:k+1]-A@(S/(1+loads))
    opt=minimize(objective,np.zeros(k+1),jac=True,bounds=[(0,None)]*(k+1),
                 method='L-BFGS-B',options={'ftol':1e-15,'gtol':1e-11,'maxiter':3000})
    x=opt.x
    ix=np.flatnonzero(x>1e-6)
    if len(ix):
        # Refine only on positive support, then check every excluded type.
        U=A[ix]
        z=x[ix]
        for _ in range(4):
            h=1+z@U
            H=(U*(S/h**2))@U.T
            z=z+np.linalg.solve(H,U@(S/h)-m[ix])
        x=np.zeros_like(x)
        x[ix]=z
    outflow=S/(1+x@A)
    g=P@outflow-m
    assert np.min(x)>-1e-8 and max(g[:k+1])<1e-7
    assert np.max(abs(x*g[:k+1]))<1e-6
    assert abs(S.sum()-sum(outflow)-x@m[:k+1])<1e-6
    return x,g

def assembly(field):
    x,g=equilibrate(field,0)
    if x[0]<1e-7: raise ValueError("blind resident cannot persist")
    advantages=[]
    for k in range(1,9):
        advantages.append(g[k])
        if g[k]<1e-8: break
        x,g=equilibrate(field,k)
        assert x[k]>1e-6
    return x,np.array(advantages)

def independent_control(field):
    """Each of 255 possible queries has an independent initial velocity.
    The full vector is visible before the query is specified. A candidate may
    choose any encoding and any table of actions given the retained message.
    Log-sum-exp bounds the best gain for all positive integer capacities b.
    """
    S,P,m=field
    x,_=equilibrate(field,0)
    F=S/(1+x[0]*P[0])
    assert x[0]>0 and abs(P[0]@F-m[0])<1e-9
    lam=2.0
    p=P[0]
    intercept=np.log1p(p*np.expm1(lam*F)).sum()/lam-m[0]
    slope=LN/lam
    c=m[1]-m[0]
    # With intercept >= 0 and c above the slope, b=1 is the hardest check.
    assert 0<=intercept and slope<c and intercept+slope<c
    print('  independent: extra gross at b bits <= %.7f + %.7f b, shared bit gain %.7f'
          %(intercept,slope,(P[1]-p)@F-c))
    # Independent cross-check by the bound on the variance of the
    # difference of two fixed action tables. Each has window probability 1/d.
    bound_one=np.sqrt(np.sum(.5*F**2*p))
    assert bound_one<c
    return intercept,slope

def coverage_control():
    from math import factorial
    print('  bits | shared guarantees | independent guarantees')
    for b in range(1,9):
        k=max(i for i in range(10) if factorial(i+1)<=2**b)
        assert factorial(k+1)<=2**b<factorial(k+2)
        print('%6d %19d %24d'%(b,2**b-1,k))
        if b==6: assert k==3


def forecast_checks():
    coverage_control()
    rng=np.random.default_rng(2691)
    u=rng.random(100000)
    for d in [2,3,9,33,150,256]:
        for b in [0,1,2,5,8]:
            center=(np.floor(u*2**b)+.5)/2**b
            prob=np.mean(d*abs(u-center)<=.5)
            assert abs(prob-min(1.,(2.**b)/d))<.007
    print('window probability, simulation checks passed')
    for s in (20,100):
        for a in ((1.5,) if s==20 else (0.,1.,1.5,2.)):
            field=gradient_field(s,a)
            x,gains=assembly(field)
            global_x,g=equilibrate(field,8)
            assert np.allclose(np.pad(x,(0,9-len(x))),global_x,atol=1e-6)
            k=len(x)-1
            print('supply',s,'exponent',a,'front',k,'extent',2**k-1,
                  'reach',(2**k-1)/k,'median',np.searchsorted(x.cumsum(),x.sum()/2))
            print('  densities',np.round(x,6),'successive gains',np.round(gains,6))
            independent_control(field)
            print('  budget used',round(x@field[2][:len(x)],5),'of',s)
            if a==1.5:
                assert k==(3 if s==20 else 6)
    for f in (0.,.5,.9,.95,1.):
        field=gradient_field(fidelity=f)
        x,gains=assembly(field)
        full,g=equilibrate(field,8)
        assert abs(gains[0]-(f*1.1-1))<1e-9
        print('cue fidelity',round(f,4),'first advantage',round(gains[0],5),
              'front via steps',len(x)-1,'if all introduced',np.nonzero(full>1e-7)[0])
    # Uncertainty grows exponentially in the alternative trajectory.
    b=np.arange(1,9)
    t=np.arange(1,256)
    for d,true_count in ((t+1,2**b-1),(2.**t,b)):
        assert np.all((2.**b[:,None]>=d).sum(axis=1)==true_count)
    # Thermal lifetime approximation used in the text, one year, 10^-6 error target.
    print('required barrier in kBT (Poisson escapes)',np.log(1.e9*365.25*86400/(-np.log1p(-1e-6))))


def plots(path,local,dyn):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from matplotlib import font_manager
    path.mkdir(exist_ok=True,parents=True)
    font='IBM Plex Sans' if 'IBM Plex Sans' in font_manager.get_font_names() else 'DejaVu Sans'
    dark='#142F43'; teal='#006D67'; clay='#B24C27'; grid='#DCE7E4'; gray='#476273'
    plt.rcParams.update({'font.family':font,'font.size':10,'axes.titlelocation':'left',
        'axes.titleweight':'bold','axes.titlesize':10.8,'text.color':dark,
        'axes.labelcolor':gray,'axes.axisbelow':True,'xtick.color':gray,
        'ytick.color':gray,'axes.spines.top':False,'axes.spines.right':False,
        'axes.spines.left':False,'axes.spines.bottom':False,'xtick.major.size':0,
        'ytick.major.size':0,'pdf.fonttype':42})
    def chart(w=7.3,h=2.4,pair=False):
        f,axes=plt.subplots(1,2 if pair else 1,figsize=(w,h))
        for a in np.atleast_1d(axes):a.grid(axis='y',color=grid,lw=.7)
        f.subplots_adjust(wspace=.29)
        return f,axes
    def save(f,n):
        f.savefig(path/(n+'.pdf'),bbox_inches='tight',pad_inches=.04)
        plt.close(f)
    f,(a,b)=chart(h=2.27,pair=True)
    j=np.arange(1,9)
    a.plot(j,(2.**j-1)/j,'o-',ms=4,color=teal,lw=2)
    a.plot(j,np.ones_like(j),'o-',ms=3,color=clay,lw=1.6)
    a.set_xlabel('retained bits');a.set_title('reliable forecasts per bit')
    a.set_xlim(.8,8.3);a.set_xticks(j);a.set_ylim(-1,34)
    a.text(1.1,24,'constant velocity',color=teal,weight='bold')
    a.text(1.1,5.9,'doubling distance',color=clay,weight='bold')
    a.set_yticks([0,10,20,30])
    for supply,color,offset in [(20,clay,-.18),(100,teal,.18)]:
        x=assembly(gradient_field(supply))[0]
        b.bar(np.arange(1,len(x))+offset,100*x[1:]/x.sum(),.34,color=color)
    b.set_xticks(np.arange(1,7));b.set_yticks([0,20,40,60],['0%','20%','40%','60%'])
    b.set_xlabel('retained bits');b.set_ylim(0,70)
    b.set_title('population at equilibrium')
    b.text(3.65,61,'supply 20',color=clay,weight='bold')
    b.text(3.65,51,'supply 100',color=teal,weight='bold')
    save(f,'reach')
    f,(a,b)=chart(h=2.20,pair=True)
    t=np.arange(1.,36)
    for k,col in [(1,gray),(3,clay),(4,teal)]:
        a.plot(t,np.minimum(1,2.**k/(t+1)),color=col,lw=2.)
    a.set_title('chance of a correct forecast');a.set_xlabel('forecast horizon')
    a.set_xlim(0,35);a.set_ylim(-.01,1.1)
    a.set_xticks([1,7,15,25,35]);a.set_yticks([0,.25,.5,.75,1])
    a.text(22,.78,'4 bits',color=teal,weight='bold')
    a.text(22,.42,'3 bits',color=clay,weight='bold')
    a.text(22,.14,'1 bit',color=gray,weight='bold')
    for supply,color,offset in [(20,clay,-.18),(100,teal,.18)]:
        x,gains=assembly(gradient_field(supply))
        b.bar(np.arange(1,len(gains)+1)+offset,gains,.34,color=color)
    b.axhline(0,color=dark,lw=.8);b.set_xticks(np.arange(1,8));b.set_ylim(-.18,.45)
    b.set_title('gain when rare');b.set_xlabel('bits in the proposed variant')
    b.text(4.3,.37,'supply 20',color=clay,weight='bold')
    b.text(4.3,.29,'supply 100',color=teal,weight='bold')
    save(f,'invasion')
    f,a=chart(h=2.48)
    _,F,alt=local
    index=np.arange(1,33)
    a.bar(index,F*1.e3,width=.8,color=np.where(F>0,teal,clay))
    a.axhline(0,color=dark,lw=.85)
    a.set_xlim(.35,32.65);a.set_ylim(-5.6,2.2)
    a.set_xticks([1,6,11,16,21,27,32]);a.set_yticks([-5,-4,-3,-2,-1,0,1,2])
    a.set_xlabel('site on the chain');a.set_ylabel('net work (scaled units)')
    a.text(16.5,1.62,'22 positions earn more than the record costs',ha='center',color=teal,weight='bold')
    a.text(16.5,-2.1,'the middle of the chain moves more slowly,',ha='center',color=dark)
    a.text(16.5,-2.87,'so its position still matters when the device acts.',ha='center',color=dark)
    save(f,'local')
    f,(a,b)=chart(h=2.38,pair=True)
    t,x,y,net=dyn
    v=net
    a.fill_between(t,np.min(v,axis=1),np.max(v,axis=1),color='#D4E9E5')
    a.plot(t,np.median(v,axis=1),color=teal,lw=2)
    a.axhline(0,lw=.7,color=dark)
    a.set_xlim(0,90);a.set_ylim(-.005,.07);a.set_yticks([0,.02,.04,.06])
    a.set_xticks([0,20,40,60,80])
    a.set_title('work per cycle');a.set_xlabel('adjustment time')
    a.text(32,.008,'median and full range',color=teal,fontsize=8.5)
    z=(x[:,:,0]**2)/(x*x).sum(axis=2)
    b.fill_between(t,z.min(axis=1),z.max(axis=1),color='#D4E9E5')
    b.plot(t,np.median(z,axis=1),color=teal,lw=2)
    b.set_xlim(0,90);b.set_xticks([0,20,40,60,80])
    b.set_ylim(-.04,1.16);b.set_yticks([0,.25,.5,.75,1],['0%','25%','50%','75%','100%'])
    b.set_xlabel('adjustment time');b.set_title('weight on the slowest motion')
    save(f,'adapt')
    f,(a,b)=chart(h=2.42,pair=True)
    j=np.arange(1,11)
    for lag,col in [(1,clay),(4,teal),(16,gray)]:
        q=spectrum(32,lag)[:10]**2
        a.plot(j,q,'o-',ms=3.5,color=col,lw=1.7,label='delay '+str(lag))
    a.set_title('squared correlation after delay')
    a.set_ylim(-.05,1.06);a.set_yticks([0,.25,.5,.75,1])
    a.axhline(.5,lw=1,ls='--',c=dark)
    a.set_xticks([1,2,3,4,5,6,7,8,9,10]);a.set_xlabel('motion, slowest first')
    a.text(7.8,.9,'delay 1',ha='center',color=clay,weight='bold')
    a.text(4.9,.38,'delay 4',ha='center',color=teal,weight='bold')
    a.text(2.8,.11,'16',ha='center',color=gray,weight='bold')
    delays=np.geomspace(.4,86,1201)
    count=[sum(spectrum(32,t)**2>.5) for t in delays]
    b.step(delays,count,where='post',color=teal,lw=2)
    b.set_title('motions worth recording')
    b.set_xscale('log',base=2)
    b.set_xticks([.5,1,2,4,8,16,32,64],['½','1','2','4','8','16','32','64'])
    b.set_yticks([0,2,4,6,8,10]);b.set_xlim(.4,86);b.set_xlabel('delay')
    b.set_ylim(-.5,10.9)
    b.text(21,6.95,'same 32 sites',color=teal,weight='bold',ha='center')
    b.text(21,5.65,'same two baths',color=teal,ha='center')
    save(f,'delays')
    f,a=chart(h=2.2)
    t=np.linspace(0,3,400)
    a.plot(t,1-h2(.5*(1-np.exp(-t))),color=teal,lw=2.2)
    a.plot(t,np.ones_like(t),color=clay,lw=1.85)
    a.set_ylim(-.07,1.2);a.set_xlim(0,3);a.set_yticks([0,.25,.5,.75,1])
    a.set_ylabel('bits per memory cell');a.set_xlabel('elapsed time in correlation times')
    a.text(2.98,1.06,'memory entropy',ha='right',color=clay,weight='bold')
    a.text(1.2,.32,'information about the original message',color=teal,weight='bold')
    a.scatter([1],[1-h2(.5*(1-np.exp(-1)))],color=teal,s=23)
    a.text(.96,.20,'0.10',color=teal,ha='right')
    save(f,'record')

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--plots',type=Path)
    args=parser.parse_args()
    forecast_checks()
    sensor_test()
    solve_checks(np.random.default_rng(9482))
    local=local_trials()
    dyn=adaptation_checks()
    print('initial positive work',sum(dyn[3][0]>0),'of',len(dyn[3][0]))
    scales()
    if args.plots:plots(args.plots,local,dyn)

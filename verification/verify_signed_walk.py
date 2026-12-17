import math
import numpy as np

def ch(a,s): return (-1)**((a&s).bit_count())
def chars(n): return [0]+[1<<i for i in range(n)]+[(1<<i)|(1<<j) for i in range(n) for j in range(i)]
def oa(n,k):
    return {sum(((i&j).bit_count()%2)<<l for l,j in enumerate(range(1,n+1))) for i in range(1<<k)}

def test_arrays():
    for n in range(2,33):
        k=n.bit_length()
        L=oa(n,k)
        assert len(L)==2**k
        assert all(sum(ch(s,c) for s in L)==0 for c in chars(n)[1:])
    S=[1,2,4,8,15]; Y=[0,4,8,12]; active=[1,2,8,15]
    assert all(sum(ch(s,c) for s in S)==1 for c in chars(4)[1:])
    assert sorted(y^s for y in Y for s in active)==list(range(16))
    print('signed Walsh identities and coverage: PASS; OA n=2..32')

def step(h,z,x):
    G=4; Y=[0,4,8,12]; S=[1,2,4,8,15]; active=[1,2,8,15]
    labels=[('b',y,None) for y in Y]+[(kind,y,s) for kind in ('w','v') for y in Y for s in active]
    idx={v:i for i,v in enumerate(labels)}; d=len(labels)
    O=np.eye(d,dtype=complex)
    H=np.array([[-1,1],[1,1]],dtype=complex)/np.sqrt(2)
    for s in S:
        mix=np.eye(d,dtype=complex)
        if s in active:
            for y in Y:
                ix=[idx['b',y,None],idx['w',y,s]]; mix[np.ix_(ix,ix)]=H
        phases=[]
        for kind,y,t in labels:
            a=(y^t if kind=='v' else y)^s
            b=int(kind=='w' and t==s and s in active)
            phases.append(np.exp(1j*h[a])*(z if b and a==x else 1))
        O=mix@np.diag(phases)@mix@O
    phases=[]
    for kind,y,t in labels:
        a=y^t if kind=='v' else y
        phases.append(np.exp(-1j*h[a])*(z.conjugate() if kind=='v' and a==x else 1))
    O=np.diag(phases)@O
    C=np.eye(d,dtype=complex)
    C0=np.array([[1/3,2*np.sqrt(2)/3],[2*np.sqrt(2)/3,-1/3]])
    for y in Y:
        C[idx['b',y,None],idx['b',y,None]]=-1
        for s in active:
            ix=[idx['w',y,s],idx['v',y,s]]; C[np.ix_(ix,ix)]=C0
    sv=np.zeros(d); sv[:G]=1/np.sqrt(G)
    R=np.eye(d)-2*np.outer(sv,sv)
    return R@C@O,sv

def ideal(z,x):
    Y=[0,4,8,12]; active=[1,2,8,15]; d=36
    M=np.zeros((d,d),dtype=complex)
    a=(1+z)/2; beta=(z-1)/2
    for g,y in enumerate(Y):
        M[g,g]=-1
        for t,s in enumerate(active):
            w=4+4*g+t; v=20+4*g+t
            if y^s==x:
                ix=[g,w,v]
                M[np.ix_(ix,ix)]=[[-a,-beta,0],[beta/3,a/3,2*np.sqrt(2)*z.conjugate()/3],[2*np.sqrt(2)*beta/3,2*np.sqrt(2)*a/3,-z.conjugate()/3]]
            else:
                M[np.ix_([w,v],[w,v])]=[[1/3,2*np.sqrt(2)/3],[2*np.sqrt(2)/3,-1/3]]
    sv=np.zeros(d); sv[:4]=0.5
    return (np.eye(d)-2*np.outer(sv,sv))@M

def test_full_walk():
    rng=np.random.default_rng(20261217)
    signs=np.array([[ch(a,s) for s in chars(4)] for a in range(16)])
    err=0; worst=1
    for theta in [math.pi/3, 1.2, 2, math.pi, 4.2, 5*math.pi/3]:
        z=np.exp(1j*theta)
        for x in [None,*range(16)]:
            coef=rng.normal(size=signs.shape[1]); h=signs@coef
            W,sv=step(h,z,x); clean=ideal(z,x)
            err=max(err,np.linalg.norm(W-np.exp(4j*coef[0])*clean,ord=2))
            p=np.sum(abs((W@sv)[4:])**2)
            expect=0 if x is None else abs(z-1)**2/16
            assert abs(p-expect)<1e-12,(theta,x,p,expect)
            if x is not None: worst=min(worst,p)
    assert err<1e-12
    print(f'physical vs ideal 36-dimensional walk: max op error {err:.3g}; min one-step p {worst:.12f}')
    assert 1-(15/16)**18>2/3
    print('18 trials guarantee',1-(15/16)**18)

if __name__=='__main__':
    test_arrays(); test_full_walk()

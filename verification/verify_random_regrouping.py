"""Independent matrix checks for random-regrouping."""
import math
import numpy as np

def components(z):
    a=(1+z)/2; beta=(z-1)/2
    M=np.array([[-a,-beta,0],[beta/3,a/3,2*np.sqrt(2)*z.conjugate()/3],
                [2*np.sqrt(2)*beta/3,2*np.sqrt(2)*a/3,-z.conjugate()/3]])
    f=np.array([1-z,3+z,2*np.sqrt(2)*z]); f/=np.linalg.norm(f)
    x=np.sqrt((4-np.sqrt(10))/8)
    r=np.array([x,(1-x*x)/(3*x),(4*x*x-1)/(6*np.sqrt(2)*x)])
    P=np.outer(r,r); C=np.eye(3)+(z-1)*P
    D=(np.eye(3)+(z-1)*(np.eye(3)-P))@np.diag([1,z.conjugate(),z.conjugate()])
    g=C@f
    assert np.linalg.norm(M@f-f)<1e-12
    assert abs(np.linalg.norm(r)-1)<1e-12
    assert abs(r@np.array([-1,1,2*np.sqrt(2)]))<1e-12
    assert abs(g[0])<1e-12 and np.linalg.norm(D@g-f)<1e-12
    d=np.array([0,-g[2].conjugate(),g[1].conjugate()])
    assert abs(np.vdot(d,g))<1e-12
    return M,C,D,f,g,d,P

def reduced(z,t,m=1,slot=0,delta_x=0.,delta_other=0.):
    M,C,D,f,g,d,P=components(z)
    def emb(q,uu=1):
        out=np.eye(4,dtype=complex); out[0,0]=uu;out[1:,1:]=q
        return out
    s=np.array([np.sqrt(1-t*t),t,0,0]); R=np.eye(4)-2*np.outer(s,s)
    def sweep(Q):
        product=np.eye(4,dtype=complex)
        for j in range(m):
            if j==slot:
                A=emb(np.exp(1j*delta_x)*Q,np.exp(1j*delta_other))
            else:
                A=np.diag([np.exp(1j*delta_other)]*2+[1,1])
            product=A@product
        return product
    p=np.array([1,1,0])/np.sqrt(2); A3=np.eye(3)+(z-1)*np.outer(p,p)
    Dc=np.eye(3)+(z-1)*(np.eye(3)-P)
    dl=emb(np.diag([1,z.conjugate(),z.conjugate()])); inv=emb(np.diag([1,1,z.conjugate()]))
    mix=emb(np.array([[-1,0,0],[0,1/3,2*np.sqrt(2)/3],[0,2*np.sqrt(2)/3,-1/3]]),uu=-1)
    cleanup=np.diag([1,1,np.exp(-3j*delta_x),np.exp(-3j*delta_x)])
    V=cleanup@sweep(C)@R@mix@inv@sweep(A3)@sweep(Dc)@dl
    if delta_x==0 and delta_other==0:
        assert np.linalg.norm(V-emb(C)@R@emb(M,-1)@emb(D))<1e-12
    basis=np.stack([s,np.r_[0,g],np.r_[0,d]],axis=1)
    return V,basis,f

def tests():
    for theta in np.linspace(math.pi/3,5*math.pi/3,201):
        z=np.exp(1j*theta); V,b,f=reduced(z,0); A=b.conj().T@V@b
        assert np.linalg.norm(A[:2,:2]-np.eye(2))<1e-12
        assert np.linalg.norm(A[:2,2])<1e-12 and np.linalg.norm(A[2,:2])<1e-12
        assert A[2,2].real<=-1/3+1e-12
        t=1e-5; Vt,bt,_=reduced(z,t); At=bt.conj().T@Vt@bt
        L=np.array([[0,-2*f[0]],[2*f[0].conjugate(),0]])
        assert np.linalg.norm((At[:2,:2]-np.eye(2))/t-L)<1e-3
    print('201 phases: transport, spectral gap, first derivative PASS')
    z=np.exp(1.1j)
    print('t, rotation error after floor(1/t) steps, residual derivative norm / (t + m/N)')
    for n in [8,12,16,20,24,28]:
        N=2**n; m=2**int(math.log2(math.sqrt(n))); t=np.sqrt(m/N)
        V,B,f=reduced(z,t,m); A=B.conj().T@V@B; j=int(1/t)
        exact=np.linalg.matrix_power(A,j)[:,0]; q=abs(f[0])
        expected=np.array([np.cos(2*q*j*t),f[0].conjugate()/q*np.sin(2*q*j*t),0])
        deriv=0
        for slot in range(m):
            a=1e-6
            Wp,b,_=reduced(z,t,m,slot,a,-a/(N-1)); Wm,_,_=reduced(z,t,m,slot,-a,a/(N-1))
            deriv=max(deriv,np.linalg.norm((Wp-Wm)@b[:,:2]/(2*a)))
        print(f'{t:.5g} {np.linalg.norm(exact-expected):.5g} {deriv/(t+m/N):.5g}')
        assert deriv/(t+m/N)<30
    print('Checks PASS (finite numerical checks, not a proof)')
def affine_and_calibration():
    # Enumerate invertible binary linear maps and translations in 2 and 3 bits.
    import itertools
    for n in (2, 3):
        N = 2**n
        pairs = np.zeros((N, N), dtype=np.int64)
        maps=0
        for columns in itertools.product(range(N), repeat=n):
            images=[0]*N
            for a in range(N):
                for i in range(n):
                    if (a >> i) & 1:
                        images[a] ^= columns[i]
            if len(set(images)) != N:
                continue
            for shift in range(N):
                maps+=1
                pairs[images[0]^shift, images[1]^shift]+=1
        assert np.all(pairs[np.eye(N,dtype=bool)]==0)
        assert np.all(pairs[~np.eye(N,dtype=bool)]==maps//(N*(N-1)))
        print(f"affine 2-transitivity: n={n}, maps={maps}, each ordered distinct pair equally frequent")
    rng=np.random.default_rng(20261217)
    # Large real coefficients test phase wrapping; circular estimates are perturbed
    # at the allowed precision, and checked on every address.
    for n in range(2,9):
        eta=1e-5/(4*n*n)
        const=rng.normal()*100
        ell=rng.normal(size=n)*100
        q=rng.normal(size=(n,n))*100
        phi=np.angle(np.exp(1j*ell))+rng.uniform(-eta,eta,n)
        qhat=np.zeros((n,n))
        for i in range(n):
            for j in range(i):
                p=np.angle(np.exp(1j*(ell[i]+ell[j]+q[i,j])))+rng.uniform(-eta,eta)
                qhat[i,j]=p-phi[i]-phi[j]
        for a in range(2**n):
            v=np.array([(a>>i)&1 for i in range(n)])
            actual=const+ell@v+sum(q[i,j]*v[i]*v[j] for i in range(n) for j in range(i))
            known=phi@v+sum(qhat[i,j]*v[i]*v[j] for i in range(n) for j in range(i))
            residual=np.angle(np.exp(1j*(actual-const-known)))
            assert abs(residual)<=1e-5+1e-10
    print("modular quadratic calibration error propagation: PASS, n=2..8")


if __name__=='__main__':
    tests()
    affine_and_calibration()

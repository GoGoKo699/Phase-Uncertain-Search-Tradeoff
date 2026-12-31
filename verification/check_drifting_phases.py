from math import cos
from cmath import exp
from itertools import product
import numpy as np
u=np.ones(3,dtype=complex)/3**.5
rho=np.outer(u,u.conj())
P=np.diag([1,0,0])
Z=np.eye(3)-2*P
for w in (.01,.3,1.):
    p=(1-cos(w))/2
    U=[np.eye(3)-(1+exp(1j*s*w))*P for s in (-1,1)]
    avg=sum(A@rho@A.conj().T for A in U)/2
    assert np.allclose(avg,p*rho+(1-p)*Z@rho@Z)
    assert not np.allclose(avg,U[0]@rho@U[0].conj().T)
print("Signed oracle mixture agrees at three nonzero widths")

"""Finite checks of the random-frame protocols and conditional trace bound."""
from itertools import product
from math import comb, exp, lgamma, sqrt
import numpy as np

# Majority linear coefficients including randomized ties (zero conditional mean).
for g in range(1, 10):
    signs = np.array(list(product((-1,1),repeat=g)))
    weights = np.sign(signs.sum(axis=1))
    linear = weights@signs/len(signs)
    assert np.allclose(linear,linear[0])
    assert np.isclose(linear.sum(),sum(comb(g,j)*abs(g-2*j) for j in range(g+1))/2**g)
    assert linear.sum() >= sqrt(g/3)

def avg_projection(k, N):
    return exp(lgamma((k+1)/2)+lgamma(N/2)-lgamma(k/2)-lgamma((N+1)/2))

for n in (1,2,5,20,100):
    keep = avg_projection(2,2*n)**2
    link = avg_projection(1,2*n)**2
    assert 1/(2*n) <= keep <= 1/n+1.e-12
    assert 1/(6*n) <= link <= 1/(2*n)
    print(n, "one mode per lab", keep, "one crossing", link)

# Arbitrary orthogonal change of coordinates on four modes with two fixed modes.
I = np.eye(2)
X = np.array([[0,1],[1,0]])
Z = np.diag([1,-1])
Y = 1j*X@Z
def tensor(items):
    out = np.eye(1)
    for m in items:
        out = np.kron(out,m)
    return out

gam = np.array([tensor([Z]*i+[p]+[I]*(3-i)) for i in range(4) for p in (X,Y)])
rho = tensor([np.diag([.3,.7]),np.diag([.8,.2]),np.diag([1,0]),np.diag([0,1])])
root = np.sqrt(rho)
rng = np.random.default_rng(130)
for _ in range(12):
    rot = np.linalg.qr(rng.normal(size=(8,8)))[0]
    u = np.linalg.norm(rot[:,:4],axis=1)
    G = np.einsum("ab,bij->aij",rot,gam)
    for a,b in product(range(4),range(4,8)):
        P = 1j*G[a]@G[b]
        trace_norm = sum(abs(np.linalg.eigvalsh(root@P@root)))
        assert trace_norm <= abs(np.trace(rho@P))+2*u[a]*u[b]+1.e-12
print("Crossing majority and mixed-mode compression checks passed.")

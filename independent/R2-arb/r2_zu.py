# Sanity (float, not part of proof): assemble Z(u) for random unit phases u_m and check D_i(Z(u)) > 0
import json, sys, numpy as np
C = json.load(open(sys.argv[1])); K = C['K']; S = 2.0**C['sbits']
from fractions import Fraction as F
r = float(F(C['r'])); B = float(F(C['B']))
I = [(a, n-a) for n in range(K+1) for a in range(n, -1, -1)]; N = len(I); ix = {m:k for k,m in enumerate(I)}
Z0 = np.array([[float(v) for v in row] for row in C['Z0']])/S
Z0[0,0] = -B/2
for e in (ix[(1,0)], ix[(0,1)]): Z0[e,0] = Z0[0,e] = r/2
Zm = {}
for cb in C['cube']:
    Z = np.zeros((N,N))
    for a,b,v in cb['Z']: Z[a,b] = v/S
    Z[cb['m'],0] = 0.5; Zm[cb['m']] = Z
def D(X, i):
    sh = [ix.get((a+(i==1), b+(i==2)), -1) for a,b in I]
    Y = -X.copy()
    ii = [a for a in range(N) if sh[a] >= 0]; si = [sh[a] for a in ii]
    Y[np.ix_(ii,ii)] += X[np.ix_(si,si)]
    return Y
rng = np.random.default_rng(0)
for trial in range(6):
    u = {m: np.exp(1j*rng.uniform(0, 2*np.pi)) for m in Zm} if trial > 0 else {m: 1.0 for m in Zm}
    Zu = Z0.astype(complex)
    for m, Z in Zm.items():
        d = sum(I[m]); Zu = Zu + r**d*(u[m]*Z + np.conj(u[m])*Z.T)
    assert np.allclose(Zu, Zu.conj().T)
    ev = [np.linalg.eigvalsh(D(Zu, i))[0] for i in (1, 2)]
    print(f'trial {trial}: min eig D_1(Z(u)) = {ev[0]:.3e}, D_2 = {ev[1]:.3e}')

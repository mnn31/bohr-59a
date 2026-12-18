# Adversarial search: maximize the degree-16 partial sum S16(H) = sum_{1<=|a|<=16} |H_a| r0^|a| over
# Herglotz functions H = c*(I+U Delta)(I-U Delta)^{-1} c, U unitary n x n, |c|=1, Delta = z I_n1 (+) w I_n2.
# Any H with S16 > B would refute the certificate.
import numpy as np, sys, time
from scipy.optimize import minimize
from scipy.linalg import expm
K = 16
r0 = 151412639/500000000
B = 576460740430463617/2**59
rp = np.array([[r0**(a+b) for b in range(K+1)] for a in range(K+1)])
mask = np.array([[1.0 if 1 <= a+b <= K else 0.0 for b in range(K+1)] for a in range(K+1)])
def S16(U, c, n1):
    n = U.shape[0]
    E1 = np.diag([1.0]*n1 + [0.0]*(n-n1)); E2 = np.eye(n) - E1
    A1 = U @ E1; A2 = U @ E2
    X = {(0,0): c.copy()}   # X[a,b] = coefficient vector of z^a w^b in (U Delta)^{a+b} c
    tot = 0.0
    for d in range(1, K+1):
        for a in range(d, -1, -1):
            b = d - a
            v = np.zeros(n, complex)
            if a >= 1: v = v + A1 @ X[(a-1,b)]
            if b >= 1: v = v + A2 @ X[(a,b-1)]
            X[(a,b)] = v
            tot += 2*abs(np.vdot(c, v)) * r0**d
    return tot
def unpack(x, n):
    Hm = np.zeros((n,n), complex)
    k = 0
    for i in range(n):
        Hm[i,i] = x[k]; k += 1
    for i in range(n):
        for j in range(i+1, n):
            Hm[i,j] = x[k] + 1j*x[k+1]; Hm[j,i] = np.conj(Hm[i,j]); k += 2
    U = expm(1j*Hm)
    c = x[k:k+n] + 1j*x[k+n:k+2*n]
    c = c/np.linalg.norm(c)
    return U, c
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
best = (0, None)
t0 = time.time()
for n in (2, 3, 4):
    for n1 in range(1, n):
        dim = n*n + 2*n
        for trial in range(12 if n < 4 else 8):
            x0 = rng.normal(size=dim)
            f = lambda x: -S16(*unpack(x, n), n1)
            res = minimize(f, x0, method='Nelder-Mead', options={'maxiter': 6000, 'xatol': 1e-10, 'fatol': 1e-15})
            res = minimize(f, res.x, method='BFGS', options={'gtol': 1e-13})
            v = -res.fun
            if v > best[0]: best = (v, (n, n1, res.x))
            print(f'n={n} n1={n1} trial={trial}: S16 = {v:.15f}  B - S16 = {B - v:.3e}', flush=True)
print('BEST', best[0], 'B - best =', B - best[0], 'n,n1=', best[1][:2], f'{time.time()-t0:.0f}s')

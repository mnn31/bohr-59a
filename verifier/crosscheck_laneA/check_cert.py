#!/usr/bin/env python3
"""From-scratch exact checker for the matrix-cube Agler certificate (lane A format, FORMAT.md).

usage: python3 -I check_cert.py cert_prefix [--fflu]     (reads cert_prefix.json and cert_prefix.npz)

What is checked, exactly (Python integers / Fractions / python-flint fmpz_mat; floats are used only
to *propose* congruence matrices whose exact consequences are then checked):
  index set I = {(a,b): a+b <= K}, order: total degree, then descending a.
  m ranges over 2 <= |m| <= K.  s = scale_bits; stored integers are numerators over 2^s.
  Z0full = Z0/2^s with border Z0full[0,0] = -B/2, Z0full[e1,0]=Z0full[0,e1]=Z0full[e2,0]=Z0full[0,e2]=r/2
           (stored Z0 must have zero row/column 0 and be symmetric).
  Z_m    = Z[m]/2^s, must have column 0 equal to e_m/2 and row 0 equal to 0.
  D_i(X)[a,b] = X[a+e_i, b+e_i] (if both |a|,|b| < K) - X[a,b].
  For i = 1,2 and every m:  C_mi = [[P_mi, D_i(Z_m)], [D_i(Z_m)^T, Q_mi]]  (P, Q symmetric) is PD.
  For i = 1,2:              M_i = D_i(Z0full) - sum_m r^{|m|} (P_mi + Q_mi)  is PD.
  T = upper bound of 2 sum_{n>K} sqrt(n) r^n (exact rationals), and B + T < 1.
Nothing is skipped by symmetry: both directions are checked from the stored P1,Q1,P2,Q2.

Mathematical consequence (page constants/59a.md, Kir2026 PROOF.md): with Z(u) = Z0full + sum_m
r^{|m|}(u_m Z_m + conj(u_m) Z_m^T), |u_m| <= 1, the blocks give D_i(Z(u)) >= M_i > 0 (compress C_mi to
(x, u x) and scale by r^{|m|}), so by Agler duality sum_{n<=K} r^n ||H_n||_1 < B for every H with
Re H > 0, H(0) = 1 (linear coefficients rotated to be >= 0); with Newman's ||H_n||_1 <= 2 sqrt(n) the
full sum is < B + T < 1, hence K_2 >= r.
"""
import sys, json, math, time
from fractions import Fraction
import numpy as np
import flint
from flint import fmpz_mat


def mons(K):
    return [(a, n - a) for n in range(K + 1) for a in range(n, -1, -1)]


def Dop(X, sh):
    """X: numpy object/int array (N x N); sh: list of shifted indices or -1. Exact."""
    N = X.shape[0]
    out = -X.copy()
    ii = [a for a in range(N) if sh[a] >= 0]
    si = [sh[a] for a in ii]
    out[np.ix_(ii, ii)] += X[np.ix_(si, si)]
    return out


def bitlen(x):
    return int(abs(int(x))).bit_length()


def pd_congruence(X, stats):
    """X: numpy object array of python ints, symmetric. Try exact proof of PD via
    integer congruence + residual diagonal dominance. Return True if proved, False if inconclusive."""
    n = X.shape[0]
    diag = [int(X[i, i]) for i in range(n)]
    if any(d <= 0 for d in diag):
        raise ValueError("nonpositive diagonal entry")
    # power-of-two balancing exponents g_i >= 0 so that G X G has comparable diagonal
    lg = [d.bit_length() for d in diag]
    mx = max(lg)
    g = [(mx - l) // 2 for l in lg]
    Xs = [[int(X[i, j]) << (g[i] + g[j]) for j in range(n)] for i in range(n)]
    mb = max(abs(v).bit_length() for row in Xs for v in row)
    E = max(0, mb - 60)
    Yf = np.array([[float(v >> E) if v >= 0 else -float((-v) >> E) for v in row] for row in Xs])
    Yf = (Yf + Yf.T) / 2
    scl = np.max(np.abs(np.diag(Yf)))
    lam = np.linalg.eigvalsh(Yf / scl)[0]
    if not lam > 0:
        return False
    try:
        L = np.linalg.cholesky(Yf / scl - 0.5 * lam * np.eye(n))
    except np.linalg.LinAlgError:
        return False
    t = 40
    Li = fmpz_mat([[int(round(v)) for v in row] for row in (L * 2.0 ** t)])
    # Yf/scl ~ Xs / (2^E * scl); write scl ~ 2^c to keep integers: choose integer weight w = round(2^E*scl)
    # F = 2^(2t) Xs - W * Li Li^T, with W a positive integer; F > 0 implies Xs > 0.
    W = int(round(scl)) << E if scl >= 1 else max(1, int(round(scl * 2.0 ** E)))
    F = fmpz_mat(Xs) * (1 << (2 * t)) - (Li * Li.transpose()) * W
    Fl = F.tolist()
    for i in range(n):
        row = Fl[i]
        di = int(row[i])
        off = sum(abs(int(v)) for v in row) - abs(di)
        if not di > off:
            stats['dd_fail'] = stats.get('dd_fail', 0) + 1
            return False
    return True


def pd_fflu(X):
    """Exact: fraction-free LU without row exchange; all leading principal minors > 0."""
    n = X.shape[0]
    A = fmpz_mat([[int(v) for v in row] for row in X])
    P, L, Dm, U = A.fflu()
    if not P.is_one():
        return False
    return all(U[i, i] > 0 for i in range(n))


def is_pd(X, stats, force_fflu=False):
    Xl = X
    for i in range(X.shape[0]):
        for j in range(i):
            if X[i, j] != X[j, i]:
                raise ValueError("not symmetric")
    if not force_fflu:
        if pd_congruence(Xl, stats):
            stats['congruence'] = stats.get('congruence', 0) + 1
            return True
    ok = pd_fflu(Xl)
    stats['fflu'] = stats.get('fflu', 0) + 1
    return ok


def isqrt_ceil(n):
    s = math.isqrt(n)
    return s if s * s == n else s + 1


def sqrt_up(x, digits=40):
    """Rational upper bound of sqrt(x), x Fraction >= 0."""
    S = 10 ** digits
    # sqrt(x) <= ceil(sqrt(ceil(x*S^2)))/S
    y = x * S * S
    yc = -((-y.numerator) // y.denominator)
    return Fraction(isqrt_ceil(yc), S)


def tail_bound(r, K, J=None):
    J = J or K + 300
    T = Fraction(0)
    rn = r ** (K + 1)
    for n in range(K + 1, J):
        T += 2 * sqrt_up(Fraction(n)) * rn
        rn *= r
    # rn = r^J ; sum_{n>=J} sqrt(n) r^n <= r^J/(1-r) * sqrt(J + r/(1-r))  (Jensen)
    T += 2 * rn / (1 - r) * sqrt_up(J + r / (1 - r))
    return T


def main():
    pref = sys.argv[1]
    force = '--fflu' in sys.argv
    meta = json.load(open(pref + ".json"))
    d = np.load(pref + ".npz")
    K = int(meta['K']); r = Fraction(meta['r']); B = Fraction(meta['B']); s = int(meta['scale_bits'])
    assert meta.get('tail') == 'newman'
    assert 0 < r < 1 and B > 0
    I = mons(K); N = len(I); idx = {m: i for i, m in enumerate(I)}
    ms = [i for i, (a, b) in enumerate(I) if a + b >= 2]
    deg = [a + b for (a, b) in I]
    sh = {1: [idx.get((a + 1, b), -1) for (a, b) in I], 2: [idx.get((a, b + 1), -1) for (a, b) in I]}
    toobj = lambda a: a if a.dtype == object else np.array(a.tolist(), dtype=object)
    def get(name):
        # plain int64 array, or exact big integers split as value = hi * 2^32 + lo (0 <= lo < 2^32)
        if name in d.files:
            return d[name]
        hi = toobj(d[name + '_hi']); lo = toobj(d[name + '_lo'])
        assert all(0 <= int(v) < 2 ** 32 for v in d[name + '_lo'].flat)
        return hi * (2 ** 32) + lo
    Z0 = toobj(get('Z0')); Z = get('Z')
    P = {1: get('P1'), 2: get('P2')}; Q = {1: get('Q1'), 2: get('Q2')}
    assert Z0.shape == (N, N) and Z.shape == (len(ms), N, N)
    for arr in (P[1], P[2], Q[1], Q[2]):
        assert arr.shape == (len(ms), N, N)
    # Z0 border placeholders zero, symmetric
    assert all(Z0[0, j] == 0 and Z0[j, 0] == 0 for j in range(N))
    assert (Z0 == Z0.T).all()
    half = 1 << (s - 1)
    for k, m in enumerate(ms):
        Zm = Z[k]
        col = [int(Zm[a, 0]) for a in range(N)]
        assert col == [half if a == m else 0 for a in range(N)], "Z_m column 0"
        assert all(int(Zm[0, b]) == 0 for b in range(N)), "Z_m row 0"
    stats = {}
    t0 = time.time()
    nblk = 0
    for i in (1, 2):
        for k, m in enumerate(ms):
            A = Dop(toobj(Z[k]), sh[i])
            Pm = toobj(P[i][k]); Qm = toobj(Q[i][k])
            C = np.block([[Pm, A], [A.T, Qm]])
            if not is_pd(C, stats, force):
                print(f"FAIL: cube block i={i} m={I[m]} not PD"); sys.exit(1)
            nblk += 1
        print(f"direction {i}: {len(ms)} cube blocks PD ({time.time()-t0:.1f}s, {stats})", flush=True)
    # main LMIs, scaled by W = 2^(s+1) q^K bden
    p, q = r.numerator, r.denominator
    bn, bd = B.numerator, B.denominator
    W = (1 << (s + 1)) * q ** K * bd
    for i in (1, 2):
        Zf = Z0 * (2 * q ** K * bd)          # = Z0/2^s * W
        Zf[0, 0] = -bn * (1 << s) * q ** K      # -B/2 * W
        for e in (idx[(1, 0)], idx[(0, 1)]):
            v = p * q ** (K - 1) * (1 << s) * bd  # r/2 * W
            Zf[e, 0] = v; Zf[0, e] = v
        Mi = Dop(Zf, sh[i])
        for k, m in enumerate(ms):
            dm = deg[m]
            coef = p ** dm * q ** (K - dm) * 2 * bd   # r^d / 2^s * W
            Mi = Mi - (toobj(P[i][k]) + toobj(Q[i][k])) * coef
        if not is_pd(Mi, stats, force):
            print(f"FAIL: main LMI M_{i} not PD"); sys.exit(1)
        print(f"main LMI M_{i} PD", flush=True)
    T = tail_bound(r, K)
    slack = 1 - B - T
    print(f"K={K} r={r} = {float(r):.15f}")
    print(f"B = {B} = {float(B):.15f}")
    print(f"T <= {float(T):.6e} (exact rational upper bound)")
    if not slack > 0:
        print("FAIL: B + T >= 1"); sys.exit(1)
    print(f"slack 1 - B - T = {float(slack):.6e} > 0")
    print(f"ALL CHECKS PASSED: {nblk} cube blocks + 2 main LMIs PD exactly; K_2 >= {r}  ({stats}, {time.time()-t0:.1f}s)")


if __name__ == "__main__":
    main()

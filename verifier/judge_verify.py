"""Judge's independent exact verifier for the lane-C sparse matrix-cube certificate
(format laneC-sparse-v1).  Written from the mathematics in PROOF.md, not from lane C's code.

Differences from lane C's verify_sparse.py:
  * every D_i(Z_m) and D_i(Z0) is built as a dense exact integer matrix (scale 2^sbits);
  * the support check is done on the dense matrix (every nonzero of D_i(Z_m) must lie in Rd x Cd);
  * positive definiteness is proved by Sylvester's criterion: the leading principal minors are
    read off the diagonal of FLINT's fraction-free (Bareiss) LU, which is required to use the
    identity permutation (no row exchange); no floating point is used anywhere;
  * the Newman tail is bounded with exact rationals (upper sqrt via isqrt) and a ratio-test
    remainder bound, not the concavity bound.
usage: python3 -I judge_verify.py cert.json
"""
import sys, json, time, math
from fractions import Fraction
from flint import fmpz_mat

def leading_minors_positive(A):
    """A: list of lists of ints (square, symmetric checked by caller). True iff all leading
    principal minors are > 0 (=> A positive definite by Sylvester)."""
    n = len(A)
    P, L, D, U = fmpz_mat(A).fflu()
    if any(int(P[i, j]) != (1 if i == j else 0) for i in range(n) for j in range(n)):
        return False, 'row exchange'
    for k in range(n):
        if not int(U[k, k]) > 0:
            return False, f'minor {k+1} <= 0'
    return True, 'ok'

def selftest():
    import random
    random.seed(1)
    for trial in range(200):
        n = random.randint(1, 7)
        A = [[0]*n for _ in range(n)]
        for i in range(n):
            for j in range(i+1):
                A[i][j] = A[j][i] = random.randint(-5, 5)
        for i in range(n): A[i][i] += random.randint(0, 12)
        minors = [int(fmpz_mat([row[:k] for row in A[:k]]).det()) for k in range(1, n+1)]
        ok, _ = leading_minors_positive(A)
        assert ok == all(m > 0 for m in minors), (A, minors)
    print('selftest: fflu leading-minor test agrees with direct determinants on 200 random matrices')

def main(path):
    t0 = time.time()
    C = json.load(open(path))
    assert C['format'] == 'laneC-sparse-v1'
    K = C['K']; sb = C['sbits']; assert isinstance(K, int) and isinstance(sb, int) and sb > 0
    S = 1 << sb
    r = Fraction(C['r']); B = Fraction(C['B'])
    p, q = r.numerator, r.denominator
    assert 0 < r < 1
    I = [(a, n - a) for n in range(K + 1) for a in range(n, -1, -1)]
    assert [tuple(x) for x in C['monomials']] == I
    N = len(I); assert N == (K + 1) * (K + 2) // 2
    pos = {al: k for k, al in enumerate(I)}
    deg = [a + b for a, b in I]
    def isint(x): return isinstance(x, int) and not isinstance(x, bool)
    # shift maps: sh_i[a] = index of a + e_i if in I else None
    sh = {1: [pos.get((a + 1, b)) for a, b in I], 2: [pos.get((a, b + 1)) for a, b in I]}
    def D(Zd, i):
        """dense D_i(Z) = J_i^T Z J_i - Z for dense integer N x N Zd"""
        s = sh[i]
        return [[(Zd[s[a]][s[b]] if s[a] is not None and s[b] is not None else 0) - Zd[a][b]
                 for b in range(N)] for a in range(N)]
    # Z0 (scaled by S, plus exact border kept separately as Fractions)
    Z0 = C['Z0']; assert len(Z0) == N and all(len(row) == N and all(isint(v) for v in row) for row in Z0)
    for a in range(N):
        assert Z0[a][0] == 0 and Z0[0][a] == 0
        for b in range(N): assert Z0[a][b] == Z0[b][a]
    e1, e2 = pos[(1, 0)], pos[(0, 1)]
    cms = [k for k in range(N) if deg[k] >= 2]
    cube = {}
    for cb in C['cube']:
        assert isint(cb['m']) and cb['m'] not in cube
        cube[cb['m']] = cb
    assert sorted(cube) == cms
    # Z_m dense integer, scaled by S; column 0 = e_m/2 (= S/2 at row m), row 0 = 0
    Zm = {}
    for m in cms:
        Zd = [[0] * N for _ in range(N)]
        seen = set()
        for a, b, v in cube[m]['Z']:
            assert isint(a) and isint(b) and isint(v) and 1 <= a < N and 1 <= b < N and (a, b) not in seen
            seen.add((a, b)); Zd[a][b] = v
        Zd[m][0] = S // 2
        Zm[m] = Zd
    swap = [pos[(b, a)] for (a, b) in I]
    # M_i scaled by T = 2 * S * q^K (all entries integral then)
    Tsc = 2 * S * q ** K
    nb = 0
    for i in (1, 2):
        # D_i(Z0full): Z0full = Z0/S with border; build scaled by Tsc exactly
        Zf = [[Fraction(v, S) for v in row] for row in Z0]
        Zf[0][0] = -B / 2
        Zf[e1][0] = Zf[0][e1] = r / 2
        Zf[e2][0] = Zf[0][e2] = r / 2
        Zs = [[v * Tsc for v in row] for row in Zf]
        assert all(v.denominator == 1 for row in Zs for v in row)
        Zs = [[int(v) for v in row] for row in Zs]
        M = D(Zs, i)
        for m in cms:
            if i == 1:
                src = cube[m]; Rd = list(src['Rd']); Cd = list(src['Cd'])
            else:
                src = cube[swap[m]]; Rd = [swap[x] for x in src['Rd']]; Cd = [swap[x] for x in src['Cd']]
            assert all(isint(x) and 0 <= x < N for x in Rd + Cd)
            assert len(set(Rd)) == len(Rd) and len(set(Cd)) == len(Cd)
            P = src['P']; Q = src['Q']; k = len(Rd); s = len(Cd)
            assert len(P) == k and all(len(rw) == k and all(isint(v) for v in rw) for rw in P)
            assert len(Q) == s and all(len(rw) == s and all(isint(v) for v in rw) for rw in Q)
            Dm = D(Zm[m], i)       # scaled by S
            Rs, Cs = set(Rd), set(Cd)
            for a in range(N):
                for b in range(N):
                    if Dm[a][b] != 0:
                        assert a in Rs and b in Cs, f'support violation m={I[m]} dir {i}'
            n = k + s
            Blk = [[0] * n for _ in range(n)]
            for x in range(k):
                for y in range(k): Blk[x][y] = P[x][y]
            for x in range(s):
                for y in range(s): Blk[k + x][k + y] = Q[x][y]
            for x in range(k):
                for y in range(s):
                    Blk[x][k + y] = Blk[k + y][x] = Dm[Rd[x]][Cd[y]]
            assert all(Blk[x][y] == Blk[y][x] for x in range(n) for y in range(n))
            ok, why = leading_minors_positive(Blk)
            if not ok:
                print(f'REJECT block m={I[m]} dir {i}: {why}'); return False
            nb += 1
            # subtract r^|m| (E P E^T + E Q E^T) / S, scaled by Tsc = 2 S q^K: factor 2 p^|m| q^(K-|m|)
            f = 2 * p ** deg[m] * q ** (K - deg[m])
            for x in range(k):
                for y in range(k): M[Rd[x]][Rd[y]] -= f * P[x][y]
            for x in range(s):
                for y in range(s): M[Cd[x]][Cd[y]] -= f * Q[x][y]
        assert all(M[a][b] == M[b][a] for a in range(N) for b in range(N))
        ok, why = leading_minors_positive(M)
        if not ok:
            print(f'REJECT M_{i}: {why}'); return False
        nb += 1
        print(f'direction {i}: {len(cms)} cube blocks + M_{i} PD (Sylvester/Bareiss), {time.time()-t0:.1f}s', flush=True)
    # Newman tail T = 2 sum_{n>K} sqrt(n) r^n, rational upper bound
    PREC = 10 ** 30
    J = K + 600
    Tub = Fraction(0)
    rn = r ** (K + 1)
    for n in range(K + 1, J):
        sq = Fraction(math.isqrt(n * PREC * PREC) + 1, PREC)   # >= sqrt(n)
        term = 2 * sq * rn
        Tub += Fraction(term.numerator * PREC * PREC // term.denominator + 1, PREC * PREC)  # round up
        rn *= r
        rn = Fraction(rn.numerator * 10**60 // rn.denominator + 1, 10**60) if rn.denominator > 10**80 else rn
    # remainder n >= J: a_n = sqrt(n) r^n, a_{n+1}/a_n <= sqrt(1+1/J) r <= rho < 1
    rho = Fraction(math.isqrt((J + 1) * PREC * PREC // J + 1) + 1, PREC) * r
    assert rho < 1
    sJ = Fraction(math.isqrt(J * PREC * PREC) + 1, PREC)
    Tub += 2 * sJ * rn / (1 - rho)   # rn >= r^J here (rounded up)
    slack = 1 - B - Tub
    print(f'B = {float(B):.15f}  T <= {float(Tub):.12e}  1 - B - T >= {float(slack):.6e}')
    if slack <= 0:
        print('REJECT: tail'); return False
    print(f'ACCEPT: K_2 >= {C["r"]}  ({nb} PD matrices, {time.time()-t0:.1f}s)')
    return True

if __name__ == '__main__':
    selftest()
    sys.exit(0 if main(sys.argv[1]) else 1)

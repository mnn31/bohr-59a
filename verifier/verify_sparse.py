"""Exact verifier for lane-C sparse matrix-cube certificates (format laneC-sparse-v1).  Self-contained:
uses only json, fractions, numpy (float hints only) and python-flint (exact integers, Arb).

Proves:  sum_{n<=K} r^n ||H_n||_1 <= B  for every H on the bidisc with Re H > 0, H(0)=1,
H_10,H_01 >= 0 (Agler / matrix-cube argument, see PROOF.md), and B + 2 sum_{n>K} sqrt(n) r^n < 1.
Checks, for i = 1, 2 and every m with 2 <= |m| <= K:
  (a) monomial list = {(a,b): a+b<=K} in the canonical order; Z_m column 0 = e_m/2, row 0 = 0;
  (b) D_i(Z_m) vanishes outside Rd_{m,i} x Cd_{m,i}  (direction 2: sets/blocks are swap images of
      the stored direction-1 data of sw(m));
  (c) the cube block [[P_{m,i}, D_i(Z_m)[Rd,Cd]], [D_i(Z_m)[Rd,Cd]^T, Q_{m,i}]] is positive definite;
  (d) M_i = D_i(Z0full) - sum_m r^|m| (E P_{m,i} E^T + E Q_{m,i} E^T) is positive definite;
  (e) B + T < 1 with T a rigorous Arb upper bound of the Newman tail.
Positive definiteness: exact integer Gram residual + strict diagonal dominance, with exact rational
LDL^T as fallback.  Every stored number must be a JSON integer (no silent coercion).
usage: python3 -I verify_sparse.py cert.json
"""
import sys, json, time
from fractions import Fraction
import numpy as np
import flint
from flint import fmpz, fmpz_mat, fmpq, arb, ctx

def I(v):
    """Strict integer: reject floats, bools and strings instead of coercing them."""
    if type(v) is not int: raise AssertionError(f'non-integer value in certificate: {v!r}')
    return v

def canon(K): return [(a, n-a) for n in range(K+1) for a in range(n, -1, -1)]

def pd_exact(Aint):
    """Aint: list of lists of Python ints, symmetric.  Return (True, method) iff proven PD."""
    n = len(Aint)
    if n == 0: return True, 'empty'
    for i in range(n):
        for j in range(i):
            if Aint[i][j] != Aint[j][i]: return False, 'asym'
        if Aint[i][i] <= 0: return False, 'nonpos diag'
    # power-of-two diagonal congruence: A' = Lam A Lam, Lam = diag(2^k_i) with k_i >= 0
    bl = [Aint[i][i].bit_length() for i in range(n)]
    top = max(bl)
    k = [(top - b)//2 for b in bl]
    As = [[Aint[i][j] << (k[i]+k[j]) for j in range(n)] for i in range(n)]
    # float version normalised to diag ~ 1
    sh = top
    F = np.array([[float(Fraction(As[i][j], 1 << sh)) for j in range(n)] for i in range(n)])
    try:
        lam = np.linalg.eigvalsh(F)[0]
        if lam < -1e-12 * max(1.0, float(np.abs(F).max())):
            # rejection needs no proof: a clearly negative float eigenvalue means 'not proven PD'
            return False, f'float lam_min {lam:.3e} < 0 (not proven PD)'
        if lam > 0:
            for t in (60, 80):
                L = np.linalg.cholesky(F - 0.5*lam*np.eye(n))
                Li = [[int(round(L[i][j]*2.0**t)) if j <= i else 0 for j in range(n)] for i in range(n)]
                LL = fmpz_mat(Li); G = LL * LL.transpose()
                # R = 2^(2t) * As / 2^sh - G  -> scale everything by 2^sh to stay integer
                ok = True
                R = [[(As[i][j] << (2*t)) - (int(G[i, j]) << sh) for j in range(n)] for i in range(n)]
                for i in range(n):
                    off = sum(abs(R[i][j]) for j in range(n) if j != i)
                    if not (R[i][i] > off): ok = False; break
                if ok: return True, f'gram-residual t={t}'
    except np.linalg.LinAlgError:
        pass
    # fallback: exact LDL^T over Q
    A = [[fmpq(v) for v in row] for row in Aint]
    for j in range(n):
        pj = A[j][j]
        if pj <= 0: return False, f'LDL pivot {j} <= 0'
        for i in range(j+1, n):
            if A[i][j] == 0: continue
            f = A[i][j] / pj
            for l in range(j+1, i+1):
                A[i][l] -= f * A[l][j]
        # keep symmetric lower only
    return True, 'exact LDL'

def main(path):
    t0 = time.time()
    C = json.load(open(path))
    assert C['format'] == 'laneC-sparse-v1'
    K = I(C['K']); sb = I(C['sbits']); den = 1 << sb
    r = Fraction(C['r']); B = Fraction(C['B'])
    assert 0 < r < 1 and B > 0
    mons = [tuple(x) for x in C['monomials']]
    assert mons == canon(K), 'monomial order'
    N = len(mons); idx = {m: i for i, m in enumerate(mons)}
    deg = [a+b for a, b in mons]
    sw = [idx[(b, a)] for (a, b) in mons]
    shifts = {1: [idx.get((a+1, b), -1) for a, b in mons], 2: [idx.get((a, b+1), -1) for a, b in mons]}
    e1, e2 = idx[(1, 0)], idx[(0, 1)]
    # Z0 full (rational): stored interior integers over 2^sb, border exact
    Z0 = [[Fraction(I(v), den) for v in row] for row in C['Z0']]
    assert len(Z0) == N and all(len(row) == N for row in Z0)
    for a in range(N):
        assert Z0[a][0] == 0 and Z0[0][a] == 0, 'Z0 border placeholders must be 0'
        for b in range(N): assert Z0[a][b] == Z0[b][a], 'Z0 symmetric'
    Z0[0][0] = -B/2
    for ee in (e1, e2): Z0[ee][0] = Z0[0][ee] = r/2
    cms = [i for i in range(N) if deg[i] >= 2]
    cube = {I(cb['m']): cb for cb in C['cube']}
    assert len(cube) == len(C['cube']), 'duplicate cube entry'
    assert sorted(cube) == cms, 'one cube entry per m with |m|>=2'
    # Z_m full (rational dict-of-entries)
    Zm = {}
    for m in cms:
        cb = cube[m]
        Z = {}
        for a, b, v in cb['Z']:
            a, b, v = I(a), I(b), I(v)
            assert 0 <= a < N and 1 <= b < N, 'Z_m entry index (column 0 is prescribed)'
            assert a != 0, 'Z_m row 0 must be zero'
            assert (a, b) not in Z
            if v: Z[(a, b)] = Fraction(v, den)
        Z[(m, 0)] = Fraction(1, 2)
        Zm[m] = Z
    def Dentries(Z, sh):
        """D(Z) = J^T Z J - Z as dict (a,b)->value, for sparse Z given as dict."""
        out = {}
        for (x, y), v in Z.items():
            out[(x, y)] = out.get((x, y), 0) - v
        inv = {s: a for a, s in enumerate(sh) if s >= 0}   # a with sh[a] = s
        for (x, y), v in Z.items():
            if x in inv and y in inv:
                key = (inv[x], inv[y]); out[key] = out.get(key, 0) + v
        return {k: v for k, v in out.items() if v != 0}
    # main matrices accumulate (rational)
    Mi = {}
    nblocks = 0
    for i in (1, 2):
        sh = shifts[i]
        # D_i(Z0) full
        M = [[-Z0[a][b] + (Z0[sh[a]][sh[b]] if sh[a] >= 0 and sh[b] >= 0 else 0) for b in range(N)] for a in range(N)]
        for m in cms:
            if i == 1:
                src = cube[m]; perm = None
            else:
                src = cube[sw[m]]; perm = sw
            Rd = [I(x) for x in src['Rd']]; Cd = [I(x) for x in src['Cd']]
            assert all(0 <= x < N for x in Rd + Cd), 'Rd/Cd index out of range'
            if perm is not None:
                Rd = [perm[x] for x in Rd]; Cd = [perm[x] for x in Cd]
            k, s = len(Rd), len(Cd)
            assert len(set(Rd)) == k and len(set(Cd)) == s
            P = [[I(v) for v in row] for row in src['P']]; Q = [[I(v) for v in row] for row in src['Q']]
            assert len(P) == k and all(len(rw) == k for rw in P) and len(Q) == s and all(len(rw) == s for rw in Q)
            Dm = Dentries(Zm[m], sh)
            Rset, Cset = set(Rd), set(Cd)
            for (a, b) in Dm:
                assert a in Rset and b in Cset, f'D_{i}(Z_{mons[m]}) entry {mons[a]},{mons[b]} outside block support'
            # block (scaled by 2^sb * 2 to make integers: D has denominator 2^sb or 2)
            Rp = {a: p for p, a in enumerate(Rd)}; Cp = {b: q for q, b in enumerate(Cd)}
            n = k + s
            Blk = [[0]*n for _ in range(n)]
            for p in range(k):
                for q in range(k): Blk[p][q] = Fraction(P[p][q], den)
            for p in range(s):
                for q in range(s): Blk[k+p][k+q] = Fraction(Q[p][q], den)
            for (a, b), v in Dm.items():
                Blk[Rp[a]][k+Cp[b]] = v; Blk[k+Cp[b]][Rp[a]] = v
            Bi = [[int(v * den) for v in row] for row in Blk]
            assert all(Fraction(Bi[x][y], den) == Blk[x][y] for x in range(n) for y in range(n)), 'grid'
            ok, how = pd_exact(Bi)
            if not ok:
                print(f'REJECT: cube block m={mons[m]} dir {i} not PD ({how})'); return False
            nblocks += 1
            cm = r ** deg[m]
            for p in range(k):
                for q in range(k): M[Rd[p]][Rd[q]] -= cm * Fraction(P[p][q], den)
            for p in range(s):
                for q in range(s): M[Cd[p]][Cd[q]] -= cm * Fraction(Q[p][q], den)
        # exact integer version of M
        import math
        L = 1
        for row in M:
            for v in row: L = math.lcm(L, v.denominator)
        Mint = [[int(v * L) for v in row] for row in M]
        ok, how = pd_exact(Mint)
        if not ok:
            print(f'REJECT: main LMI M_{i} not PD ({how})'); return False
        print(f'  direction {i}: {len(cms)} cube blocks PD, M_{i} PD ({how}); {time.time()-t0:.1f}s', flush=True)
        nblocks += 1
    # tail: T = 2 sum_{n>K} sqrt(n) r^n, rigorous upper bound with Arb
    ctx.prec = 256
    ra = arb(r.numerator) / r.denominator
    Jn = K + 400
    T = arb(0)
    for n in range(K+1, Jn):
        T += 2 * arb(n).sqrt() * ra**n
    # remainder n >= Jn: sqrt(n) <= sqrt(Jn)(1 + (n-Jn)/(2Jn)) => sum <= sqrt(Jn) r^Jn (1/(1-r) + r/(2Jn(1-r)^2))
    T += 2 * arb(Jn).sqrt() * ra**Jn * (1/(1-ra) + ra/(2*Jn*(1-ra)**2))
    slack = 1 - arb(B.numerator)/B.denominator - T
    print(f'  B = {float(B):.15f}, tail T = {T.str(10)}, 1 - B - T = {slack.str(10)}')
    if not (slack > 0):
        print('REJECT: B + T < 1 not proven'); return False
    print(f'ACCEPT: K_2 >= r = {C["r"]} = {float(r):.15f}  ({nblocks} PD blocks, {time.time()-t0:.1f}s)')
    return True

if __name__ == '__main__':
    sys.exit(0 if main(sys.argv[1]) else 1)

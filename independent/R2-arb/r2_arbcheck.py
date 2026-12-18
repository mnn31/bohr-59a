"""R2 referee: independent re-implementation of the sparse matrix-cube check, written from
PROOF.md Sections 0-7 (not from the lane checkers).  PD method differs from all lane checkers:
LDL^T in Arb ball arithmetic (python-flint arb), exact integer inputs; a matrix is accepted iff every
pivot ball is strictly positive (the exact pivots lie in the balls, so Sylvester/LDL => PD).
Also computes the minimum pivot ratio for diagnostics.
usage: python3 -I r2_arbcheck.py cert.json [--perturb KIND]
"""
import sys, json, time, math
from fractions import Fraction
from flint import arb, ctx

def ldl_arb(A, prec):
    """A: list of lists of Python ints (symmetric). Returns (ok, min_pivot_lower_bound_float)."""
    ctx.prec = prec
    n = len(A)
    W = [[arb(A[i][j]) for j in range(i + 1)] for i in range(n)]  # lower triangle, exact ints
    minp = None
    for j in range(n):
        p = W[j][j]
        if not (p > 0):
            return False, j
        # relative size: pivot / original diagonal
        rel = float((p / A[j][j]).mid()) if A[j][j] > 0 else -1.0
        minp = rel if minp is None else min(minp, rel)
        ip = 1 / p
        colj = [W[i][j] for i in range(j + 1, n)]
        for ii, i in enumerate(range(j + 1, n)):
            a = colj[ii]
            if a.is_zero():   # exact zero only (radius 0, midpoint 0)
                continue
            f = a * ip
            Wi = W[i]
            for l in range(j + 1, i + 1):
                b = W[l][j]
                if not b.is_zero():
                    Wi[l] -= f * b
    return True, minp

def main(path, perturb=None):
    t0 = time.time()
    C = json.load(open(path))
    K = C['K']; s = C['sbits']; S = 2 ** s
    assert type(K) is int and type(s) is int
    r = Fraction(C['r']); B = Fraction(C['B'])
    if perturb == 'r_up': r += Fraction(1, 10 ** 9)
    if perturb == 'B_down': B -= Fraction(1, 10 ** 9)
    I = []
    for n in range(K + 1):
        for a in range(n, -1, -1):
            I.append((a, n - a))
    assert [tuple(x) for x in C['monomials']] == I
    N = len(I); ix = {m: k for k, m in enumerate(I)}
    deg = [sum(m) for m in I]
    def isint(v): return type(v) is int
    Z0 = C['Z0']
    assert len(Z0) == N and all(len(rw) == N and all(isint(v) for v in rw) for rw in Z0)
    assert all(Z0[0][a] == 0 and Z0[a][0] == 0 for a in range(N))
    assert all(Z0[a][b] == Z0[b][a] for a in range(N) for b in range(N))
    cube = {}
    for cb in C['cube']:
        assert isint(cb['m']) and cb['m'] not in cube
        cube[cb['m']] = cb
    ms = [k for k in range(N) if deg[k] >= 2]
    assert sorted(cube) == ms
    # shift operator: D_i(X)[a,b] = X[a+e_i, b+e_i] (both in I) - X[a,b]
    def up(a, i):
        al = list(I[a]); al[i - 1] += 1
        return ix.get(tuple(al))
    # Z_m sparse dict scaled by S (integers): entries + column 0 = S/2 at row m
    Zm = {}
    for m in ms:
        d = {}
        for a, b, v in cube[m]['Z']:
            assert isint(a) and isint(b) and isint(v)
            assert 1 <= a < N and 1 <= b < N and (a, b) not in d
            if v != 0: d[(a, b)] = v
        d[(m, 0)] = S // 2
        Zm[m] = d
    def Dsparse(d, i):
        out = {}
        for (a, b), v in d.items():
            out[(a, b)] = out.get((a, b), 0) - v
        # + X[a+e_i, b+e_i]: entry (x,y) of X contributes to (a,b) with up(a)=x, up(b)=y
        down = {}
        for a in range(N):
            u = up(a, i)
            if u is not None: down[u] = a
        for (x, y), v in d.items():
            if x in down and y in down:
                k = (down[x], down[y]); out[k] = out.get(k, 0) + v
        return {k: v for k, v in out.items() if v != 0}
    swap = [ix[(b, a)] for (a, b) in I]
    p, q = r.numerator, r.denominator
    # Main matrices scaled by W = 2 * S * q^K * B.denominator
    bd = B.denominator
    Wsc = 2 * S * q ** K * bd
    stats = {'blocks': 0, 'minrel_block': 1.0}
    for i in (1, 2):
        Zf = [[Fraction(v, S) for v in rw] for rw in Z0]
        Zf[0][0] = -B / 2
        for e in (ix[(1, 0)], ix[(0, 1)]):
            Zf[e][0] = Zf[0][e] = r / 2
        Zi = [[int(v * Wsc) for v in rw] for rw in Zf]
        assert all(Fraction(Zi[a][b], Wsc) == Zf[a][b] for a in range(N) for b in range(N))
        M = [[0] * N for _ in range(N)]
        for a in range(N):
            ua = up(a, i)
            for b in range(N):
                ub = up(b, i)
                M[a][b] = (Zi[ua][ub] if ua is not None and ub is not None else 0) - Zi[a][b]
        for m in ms:
            if i == 1:
                src = cube[m]; Rd = list(src['Rd']); Cd = list(src['Cd'])
            else:
                src = cube[swap[m]]; Rd = [swap[x] for x in src['Rd']]; Cd = [swap[x] for x in src['Cd']]
            assert all(isint(x) and 0 <= x < N for x in Rd + Cd)
            assert len(set(Rd)) == len(Rd) and len(set(Cd)) == len(Cd)
            P = src['P']; Q = src['Q']; k = len(Rd); l = len(Cd)
            assert len(P) == k and all(len(rw) == k and all(isint(v) for v in rw) for rw in P)
            assert len(Q) == l and all(len(rw) == l and all(isint(v) for v in rw) for rw in Q)
            Dm = Dsparse(Zm[m], i)
            Rs = {a: t for t, a in enumerate(Rd)}; Cs = {b: t for t, b in enumerate(Cd)}
            for (a, b) in Dm:
                assert a in Rs and b in Cs, ('support', I[m], i, I[a], I[b])
            n = k + l
            Blk = [[0] * n for _ in range(n)]
            for x in range(k):
                for y in range(k): Blk[x][y] = P[x][y]
            for x in range(l):
                for y in range(l): Blk[k + x][k + y] = Q[x][y]
            for (a, b), v in Dm.items():
                Blk[Rs[a]][k + Cs[b]] = v; Blk[k + Cs[b]][Rs[a]] = v
            assert all(Blk[x][y] == Blk[y][x] for x in range(n) for y in range(n)), 'P/Q symmetric'
            ok, info = ldl_arb(Blk, 256)
            if not ok:
                print(f'REJECT cube block m={I[m]} dir {i}: pivot {info} not provably > 0'); return False
            stats['blocks'] += 1
            stats['minrel_block'] = min(stats['minrel_block'], info)
            f = 2 * bd * p ** deg[m] * q ** (K - deg[m])   # r^|m| / S * Wsc
            for x in range(k):
                for y in range(k): M[Rd[x]][Rd[y]] -= f * P[x][y]
            for x in range(l):
                for y in range(l): M[Cd[x]][Cd[y]] -= f * Q[x][y]
        assert all(M[a][b] == M[b][a] for a in range(N) for b in range(N))
        ok, info = ldl_arb(M, 2048)
        if not ok:
            print(f'REJECT M_{i}: pivot {info} not provably > 0'); return False
        print(f'dir {i}: 150 blocks + M_{i} PD (Arb LDL); M_{i} min pivot/diag = {info:.3e}; '
              f'min block pivot/diag so far = {stats["minrel_block"]:.3e}; {time.time()-t0:.0f}s', flush=True)
    # tail, Arb, own remainder bound: for n >= J, sqrt(n+1)/sqrt(n) <= sqrt(1+1/J) =: g, ratio g r < 1
    ctx.prec = 300
    ra = arb(p) / q
    J = K + 1 + 500
    T = arb(0)
    for n in range(K + 1, J):
        T += 2 * arb(n).sqrt() * ra ** n
    g = (1 + arb(1) / J).sqrt() * ra
    assert g < 1
    T += 2 * arb(J).sqrt() * ra ** J / (1 - g)
    slack = 1 - arb(B.numerator) / B.denominator - T
    print(f'T = {T.str(12)}  slack = {slack.str(12)}')
    if not slack > 0:
        print('REJECT tail'); return False
    print(f'ACCEPT r = {r} ({float(r):.12f}), {stats["blocks"]} blocks + 2 main LMIs, {time.time()-t0:.0f}s')
    return True

if __name__ == '__main__':
    kind = sys.argv[3] if len(sys.argv) > 3 and sys.argv[2] == '--perturb' else None
    sys.exit(0 if main(sys.argv[1], kind) else 1)

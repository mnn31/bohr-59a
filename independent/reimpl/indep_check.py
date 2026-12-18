#!/usr/bin/env python3
"""
Independent checker for the 59a candidate K_2 >= 151412639/500000000.

Written from STATEMENT.md / PROOF.md and the certificate data only (the lane / judge checkers
were not opened).  Style deliberately different from the other checkers:

  * all certificate algebra is done in exact Python integers / fractions.Fraction;
    D_i(X) is computed by monomial-exponent arithmetic on dictionaries (no J matrices);
  * positive definiteness is decided by an INTERVAL LDL^T (Schur-complement) elimination
    in gmpy2/MPFR with directed rounding (RoundDown for lower ends, RoundUp for upper ends).
    Every interval encloses the corresponding exact rational Schur-complement entry, so if
    every pivot interval has a strictly positive lower end, every exact pivot is > 0 and the
    exact matrix is positive definite (Sylvester / LDL^T).  No float Cholesky, no FLINT,
    no Bareiss, no Gram residual;
  * the Newman tail T = 2 sum_{n>=17} sqrt(n) r^n is bounded in closed form in exact
    rationals via AM-GM  sqrt(n) <= (n + s^2)/(2 s)  (s rational > 0), plus geometric
    series identities.  No isqrt, no Arb.

Usage:  python3 -I indep_check.py CERT.json [--control NAME] [--workers W] [--prec P]
"""
import sys, json, argparse, time, hashlib
from fractions import Fraction
import numpy as np
import gmpy2
from gmpy2 import mpfr

# ---------------------------------------------------------------- interval LDL^T
def _ctx(prec, rnd):
    c = gmpy2.get_context().copy()
    c.precision = prec
    c.round = rnd
    return c

def interval_pd(Aint, prec=256):
    """Aint: list of lists of Python ints (exact symmetric integer matrix).
    Returns (True, min_lower_pivot_as_float) if rigorously PD, else (False, info)."""
    n = len(Aint)
    for i in range(n):
        for j in range(i):
            if Aint[i][j] != Aint[j][i]:
                return False, "not symmetric"
    DN = _ctx(prec, gmpy2.RoundDown)
    UP = _ctx(prec, gmpy2.RoundUp)
    with gmpy2.context(DN):
        lo = np.array([[mpfr(x) for x in row] for row in Aint], dtype=object)
    with gmpy2.context(UP):
        hi = np.array([[mpfr(x) for x in row] for row in Aint], dtype=object)
    # sanity: conversion enclosure
    minpiv = None
    diag0 = [hi[k, k] for k in range(n)]
    for p in range(n):
        pl, ph = lo[p, p], hi[p, p]
        if not (pl > 0):
            return False, "pivot %d lower end %s <= 0" % (p, pl)
        rel = pl / diag0[p]          # informational: pivot / original diagonal
        minpiv = rel if minpiv is None or rel < minpiv else minpiv
        if p == n - 1:
            break
        cl = lo[p + 1:, p].copy()
        ch = hi[p + 1:, p].copy()
        # t = col / piv, piv in [pl, ph] with pl > 0
        with gmpy2.context(DN):
            q1 = cl / pl; q2 = cl / ph; q3 = ch / pl; q4 = ch / ph
            tl = np.minimum(np.minimum(q1, q2), np.minimum(q3, q4))
        with gmpy2.context(UP):
            q1 = cl / pl; q2 = cl / ph; q3 = ch / pl; q4 = ch / ph
            th = np.maximum(np.maximum(q1, q2), np.maximum(q3, q4))
        # product interval  t[j] * col[k]
        with gmpy2.context(DN):
            a = np.multiply.outer(tl, cl); b = np.multiply.outer(tl, ch)
            c = np.multiply.outer(th, cl); d = np.multiply.outer(th, ch)
            prl = np.minimum(np.minimum(a, b), np.minimum(c, d))
        with gmpy2.context(UP):
            a = np.multiply.outer(tl, cl); b = np.multiply.outer(tl, ch)
            c = np.multiply.outer(th, cl); d = np.multiply.outer(th, ch)
            prh = np.maximum(np.maximum(a, b), np.maximum(c, d))
        # A[j,k] - [prl, prh]
        with gmpy2.context(DN):
            lo[p + 1:, p + 1:] = lo[p + 1:, p + 1:] - prh
        with gmpy2.context(UP):
            hi[p + 1:, p + 1:] = hi[p + 1:, p + 1:] - prl
    return True, float(minpiv)

def pd_job(args):
    name, A, prec = args
    t = time.time()
    ok, info = interval_pd(A, prec)
    if not ok and prec < 1024:
        ok2, info2 = interval_pd(A, 1024)
        if ok2:
            ok, info = ok2, info2
            prec = 1024
    return name, len(A), ok, info, prec, time.time() - t

# ---------------------------------------------------------------- monomials and D_i
def my_monomials(K):
    out = []
    for n in range(K + 1):
        for a1 in range(n, -1, -1):
            out.append((a1, n - a1))
    return out

def D_sparse(X, i, mon, idx):
    """X: dict (a,b)->value (indices into mon).  Returns dict for D_i(X) = J_i^* X J_i - X,
    where (J_i^* X J_i)[a,b] = X[a+e_i, b+e_i] when both lie in I, else 0."""
    out = {}
    for (a, b), v in X.items():
        if v == 0:
            continue
        out[(a, b)] = out.get((a, b), 0) - v
        ma, mb = mon[a], mon[b]
        if ma[i] >= 1 and mb[i] >= 1:
            ea = list(ma); ea[i] -= 1
            eb = list(mb); eb[i] -= 1
            a2, b2 = idx[tuple(ea)], idx[tuple(eb)]
            out[(a2, b2)] = out.get((a2, b2), 0) + v
    return {k: v for k, v in out.items() if v != 0}

# ---------------------------------------------------------------- tail
def tail_upper(r, N0, s):
    """Rigorous upper bound on T = 2 sum_{n>=N0} sqrt(n) r^n via sqrt(n) <= (n+s^2)/(2s)."""
    assert 0 < r < 1 and s > 0
    g0 = r ** N0 / (1 - r)                                  # sum_{n>=N0} r^n
    g1 = r ** N0 * (N0 - (N0 - 1) * r) / (1 - r) ** 2       # sum_{n>=N0} n r^n
    return (g1 + s * s * g0) / s

def tail_reference(r, N0):
    import mpmath
    mpmath.mp.dps = 50
    rr = mpmath.mpf(r.numerator) / r.denominator
    return 2 * mpmath.nsum(lambda n: mpmath.sqrt(n) * rr ** n, [N0, mpmath.inf])

# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cert")
    ap.add_argument("--control", default=None)
    ap.add_argument("--workers", type=int, default=2)
    ap.add_argument("--prec", type=int, default=256)
    ap.add_argument("--only", default=None, help="comma list of block names to PD-check (debug)")
    args = ap.parse_args()
    T0 = time.time()
    raw = open(args.cert, "rb").read()
    print("sha256", hashlib.sha256(raw).hexdigest())
    d = json.loads(raw)
    ctl = args.control
    print("control:", ctl)
    fail = []

    def req(cond, msg):
        if not cond:
            fail.append(msg)
            print("FAIL:", msg)

    K = d["K"]; req(K == 16 and d["d"] == 2, "K/d")
    r = Fraction(d["r"]); B = Fraction(d["B"]); S = 2 ** d["sbits"]
    req(d["sbits"] == 60, "sbits")
    if ctl == "r_up":          # r + 2e-9, certificate otherwise unchanged
        r = r + Fraction(2, 10 ** 9)
    if ctl == "B_down":        # B - 3e-9
        B = B - Fraction(3, 10 ** 9)
    if ctl == "B_up":          # B + 3e-9 (PD stays, final inequality must fail)
        B = B + Fraction(3, 10 ** 9)
    print("r =", r, "=", float(r)); print("B =", B, "=", float(B))
    req(Fraction(d["r"]) == Fraction(151412639, 500000000), "r equals claim")
    req(Fraction(d["B"]) == Fraction(576460740430463617, 2 ** 59), "B equals STATEMENT")
    req(Fraction(d["r"]) > Fraction(2101, 6938), "r beats 2101/6938")

    mon = [tuple(x) for x in d["monomials"]]
    req(mon == my_monomials(K), "monomial order")
    N = len(mon); req(N == 153, "N")
    idx = {m: k for k, m in enumerate(mon)}
    deg = [sum(m) for m in mon]
    e = [idx[(1, 0)], idx[(0, 1)]]

    # ---- Z0 (over S), border inserted exactly as Fractions
    Z0 = [[Fraction(x) for x in row] for row in d["Z0"]]
    req(len(Z0) == N and all(len(row) == N for row in Z0), "Z0 shape")
    req(all(isinstance(x, int) for row in d["Z0"] for x in row), "Z0 integer")
    req(all(Z0[a][b] == Z0[b][a] for a in range(N) for b in range(N)), "Z0 symmetric")
    req(all(Z0[a][0] == 0 and Z0[0][a] == 0 for a in range(N)), "Z0 stored border zero")
    if ctl == "Z0_entry":      # +1/8 on an interior diagonal entry
        Z0[e[0]][e[0]] += Fraction(S, 8)
    Z0[0][0] = -B / 2 * S
    for i in range(2):
        Z0[e[i]][0] = Z0[0][e[i]] = r / 2 * S
    Z0d = {(a, b): Z0[a][b] for a in range(N) for b in range(N) if Z0[a][b] != 0}

    # ---- cube data
    cube = {}
    for c in d["cube"]:
        req(c["m"] not in cube, "dup m")
        cube[c["m"]] = c
    mlist = [k for k in range(N) if 2 <= deg[k] <= K]
    req(sorted(cube) == mlist, "cube m set (150 values)")
    if ctl == "P_negdiag":
        c = cube[idx[(2, 1)]]; c["P"][0][0] = -abs(c["P"][0][0])
    if ctl == "Zm_offsupport":
        # add an entry to Z_m whose D_1 image leaves Rd x Cd
        c = cube[idx[(3, 0)]]
        rset = set(c["Rd"]); bad = [a for a in range(1, N) if a not in rset and deg[a] < K][0]
        c["Z"].append([bad, 1, 12345])
    if ctl == "Q_scale":       # shrink every Q by 1 percent (cube blocks may fail)
        for c in cube.values():
            c["Q"] = [[x * 99 // 100 for x in row] for row in c["Q"]]

    sw = lambda k: idx[(mon[k][1], mon[k][0])]

    def dir_data(m, i):
        """(Rd, Cd, P, Q) for direction i (0-based).  Direction 2 = swap image of the stored
        direction-1 data of sw(m) (storage convention stated in PROOF.md sec. 8)."""
        if i == 0:
            c = cube[m]
            return c["Rd"], c["Cd"], c["P"], c["Q"]
        c = cube[sw(m)]
        return [sw(a) for a in c["Rd"]], [sw(b) for b in c["Cd"]], c["P"], c["Q"]

    jobs = []
    Msum = [dict(), dict()]  # sum_m r^|m| (E_R P E_R^T + E_C Q E_C^T), Fraction, over S
    for m in mlist:
        c = cube[m]
        Zm = {}
        for t in c["Z"]:
            a, b, v = t
            req(isinstance(v, int) and 0 <= a < N and 0 <= b < N, "Z_m entry type/range m=%d" % m)
            req((a, b) not in Zm, "Z_m duplicate m=%d" % m)
            req(a != 0 and b != 0, "Z_m stored row/col 0 must be empty m=%d" % m)
            Zm[(a, b)] = v
        Zm[(m, 0)] = S // 2                          # column 0 = e_m / 2, row 0 = 0
        w = r ** deg[m]
        for i in range(2):
            Rd, Cd, P, Q = dir_data(m, i)
            req(len(set(Rd)) == len(Rd) and len(set(Cd)) == len(Cd), "no repetition m=%d i=%d" % (m, i))
            req(all(0 <= a < N for a in Rd + Cd), "Rd/Cd range")
            req(len(P) == len(Rd) and all(len(x) == len(Rd) for x in P), "P shape m=%d" % m)
            req(len(Q) == len(Cd) and all(len(x) == len(Cd) for x in Q), "Q shape m=%d" % m)
            req(all(isinstance(x, int) for row in P + Q for x in row), "P/Q integer")
            Dm = D_sparse(Zm, i, mon, idx)
            rs, cs = set(Rd), set(Cd)
            off = [(a, b) for (a, b) in Dm if a not in rs or b not in cs]
            req(not off, "H3a support m=%s i=%d: %d entries outside Rd x Cd, e.g. %s"
                % (mon[m], i + 1, len(off), off[:3]))
            pr = {a: k for k, a in enumerate(Rd)}; pc = {b: k for k, b in enumerate(Cd)}
            nr, nc = len(Rd), len(Cd)
            Sblk = [[0] * nc for _ in range(nr)]
            for (a, b), v in Dm.items():
                if a in pr and b in pc:
                    Sblk[pr[a]][pc[b]] = v
            C = [list(P[k]) + Sblk[k] for k in range(nr)] + \
                [[Sblk[j][k] for j in range(nr)] + list(Q[k]) for k in range(nc)]
            jobs.append(("C[m=%s,i=%d]" % (mon[m], i + 1), C, args.prec))
            for k1, a in enumerate(Rd):
                for k2, b in enumerate(Rd):
                    if P[k1][k2]:
                        Msum[i][(a, b)] = Msum[i].get((a, b), 0) + w * P[k1][k2]
            for k1, a in enumerate(Cd):
                for k2, b in enumerate(Cd):
                    if Q[k1][k2]:
                        Msum[i][(a, b)] = Msum[i].get((a, b), 0) + w * Q[k1][k2]

    # ---- M_i = D_i(Z0) - Msum_i, scaled to an exact integer matrix
    for i in range(2):
        DZ0 = D_sparse(Z0d, i, mon, idx)
        M = [[DZ0.get((a, b), 0) - Msum[i].get((a, b), 0) for b in range(N)] for a in range(N)]
        L = 1
        for row in M:
            for x in row:
                L = L * x.denominator // gmpy2.gcd(L, x.denominator)
        L = int(L)
        Mi = [[int(x * L) for x in row] for row in M]
        req(all(x * L == int(x * L) for row in M for x in row), "M scaling exact")
        print("M_%d: common denominator has %d bits, max entry %d bits"
              % (i + 1, L.bit_length(), max(abs(x) for row in Mi for x in row).bit_length()))
        jobs.append(("M_%d" % (i + 1), Mi, args.prec))
    print("structural phase done (%.1fs); %d PD checks queued" % (time.time() - T0, len(jobs)))

    if args.only:
        keep = set(args.only.split(","))
        jobs = [j for j in jobs if j[0] in keep]
    # ---- PD checks: M first, then big blocks first
    jobs.sort(key=lambda j: (not j[0].startswith("M_"), -len(j[1])))
    npd = 0
    worst = []
    if args.workers > 1:
        import multiprocessing as mp
        with mp.Pool(args.workers) as pool:
            res = pool.imap_unordered(pd_job, jobs)
            for name, n, ok, info, prec, dt in res:
                npd += 1
                if ok:
                    worst.append((info, name))
                if not ok:
                    req(False, "PD %s (n=%d): %s" % (name, n, info))
                elif name.startswith("M_") or npd % 25 == 0:
                    print("  PD ok %-22s n=%3d prec=%d min(piv/diag)=%.3e %.1fs [%d/%d]"
                          % (name, n, prec, info, dt, npd, len(jobs)), flush=True)
    else:
        for j in jobs:
            name, n, ok, info, prec, dt = pd_job(j)
            npd += 1
            if not ok:
                req(False, "PD %s (n=%d): %s" % (name, n, info))
            else:
                print("  PD ok %-22s n=%3d prec=%d %.1fs" % (name, n, prec, dt), flush=True)

    if worst:
        worst.sort()
        print("PD checks passed: %d of %d; smallest pivot/diagonal ratios: %s"
              % (len(worst), len(jobs), ", ".join("%s %.3e" % (nm, v) for v, nm in worst[:4])))
    # ---- tail and final inequality
    s = Fraction(418, 100)
    T = tail_upper(r, K + 1, s)
    Tref = tail_reference(r, K + 1)
    print("tail upper bound (AM-GM, s=%s) T <= %.12e ; mpmath reference T = %s"
          % (s, float(T), str(Tref)[:16]))
    req(float(T) >= float(Tref), "tail bound >= reference (sanity)")
    slack = 1 - B - T
    print("1 - B - T_upper = %.10e (exact rational sign check)" % float(slack))
    req(slack > 0, "B + T < 1")
    print("elapsed %.1fs" % (time.time() - T0))
    if fail:
        print("RESULT: REJECT (%d failures)" % len(fail))
        sys.exit(1)
    print("RESULT: ACCEPT  K_2 >= %s = %.12f" % (r, float(r)))

if __name__ == "__main__":
    main()

"""Convert a lane-C sparse certificate (format laneC-sparse-v1, read as JSON data only) into the
dense lane-A format (FORMAT.md) so that check_cert.py can re-check it from scratch.

Embedding: P'_m, Q'_m are placed on rows Rd_m / Cd_m; the complementary diagonal gets +1 unit
(2^-s), which keeps every dense cube block positive definite iff the reduced block is, and changes
M_i by -r^|m| 2^-s on that diagonal (check_cert.py re-verifies M_i exactly, so nothing is assumed).
Direction 2 data: P'_{m,2} = Pi P'_{sw m,1} Pi (as lane C prescribes); check_cert.py rebuilds the
direction-2 blocks from D_2(Z_m) independently.
usage: python3 -I from_laneC.py laneC_cert.json out_prefix
"""
import sys, json, numpy as np

src, out = sys.argv[1], sys.argv[2]
C = json.load(open(src))
assert C['format'] == 'laneC-sparse-v1'
K = int(C['K']); s = int(C['sbits'])
mons = [(a, n - a) for n in range(K + 1) for a in range(n, -1, -1)]
assert [tuple(x) for x in C['monomials']] == mons
N = len(mons); idx = {m: i for i, m in enumerate(mons)}
sw = np.array([idx[(b, a)] for (a, b) in mons])
ms = [i for i, (a, b) in enumerate(mons) if a + b >= 2]
def arr(x):
    return np.array(x, dtype=object)
Z0 = arr(C['Z0'])
border = [int(Z0[0, j]) for j in range(N)] + [int(Z0[j, 0]) for j in range(N)]
print("Z0 stored border nonzeros:", sum(1 for v in border if v != 0), "(zeroed; check_cert inserts the exact border)")
Z0[0, :] = 0; Z0[:, 0] = 0
cube = {c['m']: c for c in C['cube']}
assert sorted(cube) == ms
Z = np.zeros((len(ms), N, N), dtype=object)
P1 = np.zeros_like(Z); Q1 = np.zeros_like(Z)
nb = 0
for k, m in enumerate(ms):
    c = cube[m]
    for (a, b, v) in c['Z']:
        if a == 0 or b == 0:
            nb += 1
            continue
        assert Z[k, a, b] == 0
        Z[k, a, b] = int(v)
    Z[k, m, 0] = 2 ** (s - 1)
    Rd, Cd = np.array(c['Rd']), np.array(c['Cd'])
    P = arr(c['P']); Q = arr(c['Q'])
    P1[k] = np.eye(N, dtype=np.int64).astype(object); Q1[k] = np.eye(N, dtype=np.int64).astype(object)
    P1[k][np.ix_(Rd, Rd)] = P; Q1[k][np.ix_(Cd, Cd)] = Q
print("Z border entries skipped from stored lists:", nb)
pos = {m: k for k, m in enumerate(ms)}
P2 = np.stack([P1[pos[sw[m]]][np.ix_(sw, sw)] for m in ms])
Q2 = np.stack([Q1[pos[sw[m]]][np.ix_(sw, sw)] for m in ms])
def split(name, a):
    a = np.array(a, dtype=object)
    lo = np.vectorize(lambda v: int(v) % (2 ** 32), otypes=[object])(a)
    hi = (a - lo) // (2 ** 32)
    assert all(abs(int(v)) < 2 ** 62 for v in hi.flat)
    return {name + '_hi': hi.astype(np.int64), name + '_lo': lo.astype(np.int64)}
arrs = {}
for name, a in (('Z0', Z0), ('Z', Z), ('P1', P1), ('Q1', Q1), ('P2', P2), ('Q2', Q2)):
    arrs.update(split(name, a))
np.savez_compressed(out + ".npz", **arrs)
json.dump(dict(K=K, r=C['r'], B=C['B'], scale_bits=s, tail="newman",
               source=src, note="converted from lane C sparse format by from_laneC.py"),
          open(out + ".json", "w"), indent=1)
print("wrote", out)

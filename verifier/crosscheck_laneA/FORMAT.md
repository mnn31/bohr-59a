# Certificate format (lane A, "scaled" convention)

Files: `<prefix>.json` (metadata) and `<prefix>.npz` (integer arrays, numpy int64).

json: `K` (truncation degree), `r` and `B` as exact fractions `"p/q"`, `scale_bits` = s,
`tail` = `"newman"`.

Index set I = {(a,b): a+b <= K}, ordered by total degree and, inside a degree, by descending a:
(0,0),(1,0),(0,1),(2,0),(1,1),(0,2),... ; N = |I|. The cube indices m are the elements of I with
|m| >= 2, in the same order (nm = N - 3 of them).

npz arrays (all entries are numerators over 2^s):

| array | shape | meaning |
|---|---|---|
| Z0 | (N,N) | interior of Z0; row/column 0 must be zero (placeholders) |
| Z  | (nm,N,N) | Z_m; column 0 must equal e_m * 2^(s-1) (i.e. 1/2 at row m), row 0 zero |
| P1, Q1 | (nm,N,N) | P'_{m,1}, Q'_{m,1} (direction z1), symmetric |
| P2, Q2 | (nm,N,N) | P'_{m,2}, Q'_{m,2} (direction z2), symmetric |

Exact rational border of Z0: Z0full[0,0] = -B/2, Z0full[e1,0] = Z0full[0,e1] = Z0full[e2,0] = Z0full[0,e2] = r/2.

D_i(X)[a,b] = X[a+e_i, b+e_i] (when |a|,|b| < K, i.e. both shifted monomials are retained) - X[a,b].

Conditions (all must hold exactly, for i = 1,2 and every m):

    C'_{m,i} = [[P'_{m,i}, D_i(Z_m)], [D_i(Z_m)^T, Q'_{m,i}]]  positive definite
    M_i      = D_i(Z0full) - sum_m r^{|m|} (P'_{m,i} + Q'_{m,i})  positive definite
    B + 2 sum_{n>K} sqrt(n) r^n < 1

This is Kirschenman's/Abi-Farah's matrix-cube condition with P_{m,i} = r^{|m|} P'_{m,i},
Q_{m,i} = r^{|m|} Q'_{m,i}: the block [[P, c D],[c D^T, Q]] equals c * C' (c = r^{|m|} > 0),
so the two conventions are equivalent block by block.

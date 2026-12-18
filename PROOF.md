# Proof that K_2 >= 151412639/500000000

Notation as in `STATEMENT.md`. Throughout, K = 16, r = r0 = 151412639/500000000, and
B = 576460740430463617/2^59. Both are the exact rationals stored in `k16_r302825278.json`.

The argument is the truncated Agler-Herglotz SDP / matrix-cube method of [AF2026] and [Kir2026]
on the page, here at total degree 16. The only structural change is that the cube blocks are
*sparse*: they live on row and column sets Rd, Cd. Lemma 4 shows that this changes nothing. Every
step is written out below. Two steps use cited theorems: Agler's theorem (Section 2) and the
standard expansion of a holomorphic Hilbert-space-valued map. Everything else is proved here.

## 0. Index set and operators

* I = {alpha in N_0^2 : |alpha| <= K}, with N = |I| = (K+1)(K+2)/2 = 153.
  The order is by total degree, then by descending alpha_1: (0,0), (1,0), (0,1), (2,0), (1,1), ...
  Index 0 is (0,0).
* e_1 = (1,0) and e_2 = (0,1).
* For i = 1, 2, let J_i be the N x N 0/1 matrix with (J_i)[a,b] = 1 iff a = b + e_i.
* For a complex N x N matrix X put

      D_i(X) := J_i^* X J_i - X,   so that   (J_i^* X J_i)[a,b] = X[a+e_i, b+e_i] if a+e_i, b+e_i in I, else 0.

  Also (J_i G J_i^*)[a,b] = G[a-e_i, b-e_i] when a_i, b_i >= 1, and 0 otherwise. This needs only
  entries of G indexed by I, because a - e_i is in I whenever a is in I and a_i >= 1.
* D_i is linear, D_i(X^T) = D_i(X)^T, and D_i(X^*) = D_i(X)^*.
* tr(Z J_i G J_i^*) = tr(J_i^* Z J_i G) (cyclicity).

## 1. Reduction to the Carathéodory class

Let f in S_2 and r > 0.

* Replacing f by e^{i phi} f, and z_j by e^{i psi_j} z_j, keeps f in S_2 and keeps every
  |f_alpha|. So we may assume a := f(0) is in [0,1). It is < 1 because f maps into the open disc.
* Put H := (1 - f)/(1 - a). H is holomorphic on D^2, H(0) = 1, and Re H > 0, since
  Re(1 - f) >= 1 - |f| > 0.
* f = 1 - (1-a) H, so f_alpha = -(1-a) H_alpha for alpha != 0, and

      ||f_r||_1 = a + (1-a) sum_{n>=1} r^n ||H_n||_1,     ||H_n||_1 := sum_{|alpha| = n} |H_alpha|.      (1.1)

  The rearrangement is of nonnegative terms.
* The rotation z_j -> e^{i psi_j} z_j multiplies H_alpha by e^{i <psi, alpha>}. Choosing psi
  suitably makes H_{e_1} >= 0 and H_{e_2} >= 0 (real). We assume this from now on.

**Goal.** Show sum_{n>=1} r^n ||H_n||_1 <= B + T < 1 for every such H. Then (1.1) gives
||f_r||_1 <= a + (1-a)(B+T) < 1 for every f in S_2. So r0 belongs to the set in the definition
of K_2, and K_2 >= r0.

## 2. Agler decomposition and the coefficient identity

**Cited theorem (Agler's theorem on the bidisc).** For every holomorphic g : D^2 -> closed unit
disc there are Hilbert spaces H_1, H_2 and holomorphic maps u_i : D^2 -> H_i such that

    1 - g(z) conj(g(w)) = sum_{i=1,2} (1 - z_i conj(w_i)) <u_i(z), u_i(w)>    for all z, w in D^2.

Sources and how they combine:

* J. Agler, "On the representation of certain holomorphic functions defined on a polydisc",
  Topics in Operator Theory: Ernst D. Hellinger Memorial Volume, Oper. Theory Adv. Appl. 48,
  Birkhäuser, Basel, 1990, pp. 47-66 (zbMATH 0733.32002, MR1207393). This proves the
  representation for the Schur-Agler class: holomorphic g with ||g(T)|| <= 1 for every pair T of
  commuting strict contractions.
* T. Andô, "On a pair of commutative contractions", Acta Sci. Math. (Szeged) 24 (1963), 88-90.
  Andô's inequality says that every Schur function on D^2 has ||g(T)|| <= 1 for such pairs, so on
  the bidisc the Schur-Agler class is the whole Schur class and Agler's representation applies to
  every holomorphic g : D^2 -> closed unit disc.
* Textbook form of both steps: J. Agler and J. E. McCarthy, *Pick Interpolation and Hilbert
  Function Spaces*, Graduate Studies in Mathematics 44, AMS, 2002 (MR1882259): Chapter 10 (Andô's
  dilation theorem) and Chapter 11 (the bidisk).

**Why the u_i are holomorphic.** The representation comes with a transfer-function realization:
there is a unitary colligation [[A, B], [C, D]] on C ⊕ (H_1 ⊕ H_2) such that
g(z) = A + B Δ(z) (I - D Δ(z))^{-1} C with Δ(z) = z_1 I_{H_1} ⊕ z_2 I_{H_2}. Put
u(z) := (I - D Δ(z))^{-1} C, which is holomorphic on D^2 because ||D Δ(z)|| <= max |z_j| < 1, and
let u_i(z) be its component in H_i. Unitarity of the colligation gives the identity above with
these u_i. So the u_i are holomorphic Hilbert-space-valued maps, not only factors of positive
kernels.

The page uses this decomposition in the same form in the [AF2026] row. *Status:* cited, not
re-proved. The exact theorem numbers in the book were not re-checked here.

**Application.** Let g := (H - 1)/(H + 1). Since Re H > 0, g is holomorphic with |g| < 1, and
H = (1+g)/(1-g). A direct computation gives

    H(z) + conj(H(w)) = 2 (1 - g(z) conj g(w)) / ((1 - g(z)) (1 - conj g(w)))
                      = sum_i (1 - z_i conj w_i) <v_i(z), v_i(w)>,       v_i := sqrt(2) u_i / (1 - g).   (2.1)

Each v_i is holomorphic.

**Expansion.** A holomorphic map v : D^2 -> (Hilbert space) has a norm-convergent expansion
v(z) = sum_alpha c_alpha z^alpha with vector coefficients c_alpha. The convergence is absolute
and locally uniform. This is the standard vector-valued Cauchy formula on polydiscs, cited and
not re-proved. Hence

    <v_i(z), v_i(w)> = sum_{a,b} gamma^i_{ab} z^a conj(w)^b,   gamma^i_{ab} = <c^i_a, c^i_b>.

So G_i := (gamma^i_{ab})_{a,b in I} is a **Gram matrix**: it is Hermitian positive semidefinite.

**Coefficient identity.** Put zeta := conj w. Both sides of (2.1) are absolutely convergent power
series in the four variables (z, zeta) on D^2 x D^2, so both sides define the same holomorphic
function of (z, zeta) on D^2 x D^2. The coefficients of a power series of a holomorphic function
are unique, so we may compare the coefficients of z^a zeta^b for a, b in I.

* Left side: E[a,b] := [b=0] H_a + [a=0] conj(H_b). Thus E[0,0] = 2, E[alpha,0] = H_alpha,
  E[0,alpha] = conj(H_alpha) for alpha != 0, and E is 0 elsewhere.
* Right side: sum_i ( G_i[a,b] - G_i[a-e_i, b-e_i] ), where the second term is present only
  when a_i, b_i >= 1.

Hence

    E = sum_i ( G_i - J_i G_i J_i^* )      (N x N, exact; no truncation error).            (2.2)

## 3. Weak duality

**Lemma 3.** Let Z be a Hermitian N x N matrix with Z[0,0] = -B/2 and Z[alpha,0] = lambda_alpha/2
for alpha != 0. Suppose D_1(Z) >= 0 and D_2(Z) >= 0. Then

    Re sum_{alpha != 0} lambda_alpha conj(H_alpha) <= B.

*Proof.*

* By (2.2) and cyclicity,
  tr(Z E) = sum_i [tr(Z G_i) - tr(J_i^* Z J_i G_i)] = - sum_i tr(D_i(Z) G_i).
  Each term tr(D_i(Z) G_i) is >= 0, since the trace of a product of two Hermitian PSD matrices
  is >= 0. So tr(Z E) <= 0.
* Directly, tr(Z E) = sum_{a,b} Z[a,b] E[b,a] = Z[0,0]·2 + sum_{alpha != 0} (Z[alpha,0] E[0,alpha] + Z[0,alpha] E[alpha,0])
  = -B + sum_{alpha != 0} ( (lambda_alpha/2) conj(H_alpha) + (conj(lambda_alpha)/2) H_alpha )
  = -B + Re sum lambda_alpha conj(H_alpha).  ∎

## 4. The (sparse) matrix cube

The certificate supplies the following data (all real, rational):

* a symmetric Z0 (N x N) with border Z0[0,0] = -B/2, Z0[e_i,0] = Z0[0,e_i] = r/2, and
  Z0[alpha,0] = Z0[0,alpha] = 0 for |alpha| >= 2;
* for each m in I with 2 <= |m| <= K (150 values), a real matrix Z_m whose column 0 is e_m/2 and
  whose row 0 is 0;
* for each such m and each i in {1,2}, index lists Rd = Rd_{m,i} and Cd = Cd_{m,i} (each without
  repetition), and real symmetric P_{m,i} (|Rd| x |Rd|) and Q_{m,i} (|Cd| x |Cd|).

Let E_R and E_C be the 0/1 embedding matrices of Rd and Cd into I.

**Hypotheses** (these are exactly what the checkers verify):

* (H3a) D_i(Z_m) vanishes outside the rows Rd and the columns Cd.
* (H3b) The block C_{m,i} = [[P_{m,i}, D_i(Z_m)[Rd,Cd]], [D_i(Z_m)[Rd,Cd]^T, Q_{m,i}]] is positive
  definite.
* (H4) M_i := D_i(Z0) - sum_m r^{|m|} (E_R P_{m,i} E_R^T + E_C Q_{m,i} E_C^T) is positive definite,
  for i = 1, 2.

**Lemma 4.** Under (H3a) and (H3b), for every x in C^N and every u in C with |u| = 1,

    x^* ( u D_i(Z_m) + conj(u) D_i(Z_m)^T ) x  >=  - x^* (E_R P E_R^T + E_C Q E_C^T) x.

*Proof.*

* Put Dm = D_i(Z_m), and let S = Dm[Rd,Cd]. By (H3a), x^* Dm x = x_R^* S x_C and
  x^* Dm^T x = x_C^* S^T x_R, where x_R = (x_a)_{a in Rd} and x_C = (x_b)_{b in Cd}.
* Evaluate the real PD block C_{m,i} (hence Hermitian PSD over C) at v = (x_R ; u x_C):

      0 <= v^* C v = x_R^* P x_R + |u|^2 x_C^* Q x_C + u x_R^* S x_C + conj(u) x_C^* S^T x_R.

* With |u| = 1 this is the claim, because x_R^* P x_R = x^* E_R P E_R^T x, and similarly for Q.  ∎

Rd and Cd may overlap; the argument does not use disjointness. Lemma 4 is exactly the
dense matrix-cube step of [Kir2026] with P and Q padded by zeros.

**Corollary.** Take any phases u_m (|u_m| = 1) and set

    Z(u) := Z0 + sum_m r^{|m|} ( u_m Z_m + conj(u_m) Z_m^T ).

* Z(u) is Hermitian.
* Z(u)[0,0] = -B/2, Z(u)[e_i,0] = r/2, and Z(u)[m,0] = r^{|m|} u_m / 2 for |m| >= 2.
  This uses the prescribed column 0 of Z_m and the fact that row 0 of Z_m is 0, so that
  Z_m^T[m,0] = 0.
* By linearity of D_i and Lemma 4 with weights r^{|m|} > 0,

      D_i(Z(u)) >= D_i(Z0) - sum_m r^{|m|} (E_R P E_R^T + E_C Q E_C^T) = M_i > 0      (i = 1, 2).

## 5. The truncated sum

Let u_m := H_m/|H_m| if H_m != 0, and u_m := 1 otherwise. Apply Lemma 3 to Z = Z(u). Then
lambda_{e_i} = r, lambda_m = r^{|m|} u_m, and lambda_alpha = 0 for |alpha| > K, so

    sum_{1 <= |alpha| <= K} r^{|alpha|} |H_alpha|  =  r (H_{e_1} + H_{e_2}) + sum_m r^{|m|} |H_m|  <=  B.     (5.1)

This uses H_{e_i} >= 0 from Section 1.

## 6. The Newman tail

**Lemma 6a (Carathéodory).** Let h be holomorphic on D with Re h > 0 and h(0) = 1, and write
h = sum c_n t^n. Then |c_n| <= 2 for n >= 1.

*Proof.* Fix 0 < rho < 1 and n >= 1. Then:

* c_n rho^n = (1/2pi) ∫ h(rho e^{it}) e^{-int} dt;
* 0 = (1/2pi) ∫ h(rho e^{it}) e^{int} dt, and conjugating, 0 = (1/2pi) ∫ conj(h(rho e^{it})) e^{-int} dt.

Adding the two gives c_n rho^n = (1/pi) ∫ Re h(rho e^{it}) e^{-int} dt. Hence

    |c_n| rho^n <= (1/pi) ∫ Re h(rho e^{it}) dt = 2 Re h(0) = 2.

Now let rho -> 1.  ∎

**Lemma 6b (Newman-type bound).** For n >= 1, ||H_n||_1 <= 2 sqrt(n).

*Proof.*

* For zeta in T^2, the function t -> H(t zeta) satisfies Lemma 6a, and its n-th coefficient is
  H_n(zeta) := sum_{|alpha|=n} H_alpha zeta^alpha. So |H_n| <= 2 on T^2.
* Let q(x) := H_n(x,1) = sum_{j=0}^n a_j x^j, with a_j = H_{(j,n-j)}. Then |q| <= 2 on |x| = 1.
* Choose |v| = 1 such that a_0 and a_n v^n have the same argument. Let omega = e^{2 pi i/n} and
  x_k = v omega^k, for k = 0..n-1.
* Then q(x_k) = b_0 + sum_{j=1}^{n-1} b_j omega^{jk}, with b_0 = a_0 + a_n v^n and b_j = a_j v^j.
* Discrete Parseval gives (1/n) sum_k |q(x_k)|^2 = sum_{j=0}^{n-1} |b_j|^2. Hence sum |b_j|^2 <= 4.
* By Cauchy-Schwarz over these n numbers,

      ||H_n||_1 = |a_0| + |a_n| + sum_{j=1}^{n-1} |a_j| = sum_j |b_j| <= sqrt(n) · 2.  ∎

**Tail value.** T := 2 sum_{n >= 17} sqrt(n) r^n. Three independent rigorous upper bounds were
computed:

| method | bound on T |
|---|---|
| judge, `judge_verify.py`: exact rationals; sqrt rounded up by isqrt; terms n < 616; remainder by the ratio sqrt(1+1/J) r < 1 | 1.813641815168e-8 |
| lane C, `verify_sparse.py`: Arb ball at 256 bits; terms n < 416; tangent-line concavity remainder | [1.813641815e-8 +/- 1.68e-18] |
| lane A, `check_cert.py`: exact rationals; Jensen remainder | 1.813642e-8 |

## 7. Conclusion

* B = 576460740430463617/2^59 = 0.999999979403697782..., and T < 1.8136419e-8.
* 1 - B - T >= 2.459884e-9 > 0. This is exact: B is rational, and T is a rigorous upper bound.
* By (5.1) and Lemma 6b, sum_{n>=1} r^n ||H_n||_1 <= B + T < 1. By Section 1, ||f_r||_1 < 1 for
  every f in S_2.
* So r0 = 151412639/500000000 is in the set whose sup defines K_2, and K_2 >= r0.  ∎

## 8. What was checked, and by whom

Hypotheses (H3a), (H3b) and (H4) for both directions, together with the structural conditions
of Section 4, were checked as follows.

The structural conditions are:

* the monomial order;
* Z0 symmetric, with zero stored border and the exact border inserted by the checker;
* Z_m column 0 = e_m/2 and row 0 = 0;
* integer entries over 2^60.

The direction-2 lists and matrices are the swap images (z1 <-> z2) of the stored direction-1 data
for sw(m). The lemma allows any data, so this is only a storage convention. Every checker builds
D_2(Z_m) from Z_m itself and checks every one of the 300 blocks; no block is skipped by symmetry.

| checker | author | PD method | result (run by) |
|---|---|---|---|
| `verify_sparse.py` (lane C's own) | lane C | float Cholesky -> rounded integer L; exact integer residual 2^{2t} A - L L^T strictly diagonally dominant; exact LDL^T fallback | ACCEPT, slack 2.459884066e-9. Re-run by the judge, 8.5 s |
| `judge_verify.py` | judge (this folder), written from Sections 0-6 | Sylvester: all leading principal minors > 0, read from FLINT's fraction-free (Bareiss) LU with identity permutation required; **no floating point at all**; dense D_i(Z_m) support check | ACCEPT, 302 PD matrices, 242 s (`logs/judge_verify_k16_r302825278.log`) |
| `crosscheck_laneA/check_cert.py` on the dense embedding from `from_laneC.py` | lane A | Gram residual + diagonal dominance, fflu fallback | ACCEPT (`crosscheck_laneA/*.log`). Re-run by the judge, see `logs/` |
| lane B's `verify_flint.py` (not included here) on lane C's dense embedding | lane B | Gram residual; charpoly fallback | ACCEPT, slack 2.4599e-9 (`logs/laneB_flint_k16_278.log`; lane C's run, not re-run by the judge) |

**Red controls**, run by the judge with `judge_verify.py` (`logs/controls_judge.log`):

* a negative P diagonal entry: REJECT;
* Z0 entry +1/8: REJECT;
* r + 2e-9: REJECT;
* B + 3e-9: REJECT.

Lane C reports 15/15 controls with its own checker (`logs/controls_laneC_k16_278.log`).

After the referee reports, `verify_sparse.py` was hardened: it now rejects any stored value that is
not a JSON integer (it used to coerce with `int(v)`), any duplicate cube entry, and any Rd/Cd index
outside 0..N-1. The certificate is unchanged and the hardened checker accepts it (8.5 s); a float in
P, a negative Rd index and a negative P diagonal entry are rejected (`logs/controls_hardened.log`).

**Sanity check (not part of the proof).** For the page's explicit extremal family H = 1 + 2 h_theta
at theta* = 0.6838344036..., the degree-16 partial sum at r0 is 0.99999997809937, computed with
mpmath at 40 digits. This is <= B = 0.99999997940370, as it must be, since (5.1) holds for that H.
The difference is B - W = 1.3e-9.

## 9. VERIFIED vs INFERRED

**VERIFIED by the judge, by computation in this session:**

* SHA-256 of the certificate.
* ACCEPT by lane C's checker.
* ACCEPT by the judge's own float-free Sylvester/Bareiss checker.
* ACCEPT by lane A's checker (re-run).
* The red controls.
* The rational tail bound.
* The comparison with 2101/6938.
* No open PR in the local clone carries a higher 59a lower bound.
* Refresh, 18 Dec 2026: r0 > 5202498353/2^34 = 0.302825260034... ([NW2026-59b], the page's record on that day)
  by 1.7966e-8, in exact rationals; every checker re-run from scratch (`RERUN_18DEC.md`).

**VERIFIED by proof, written above:** Sections 0, 1, 3, 4, 5, 6 and 7, and the reduction from the
page's definition.

**Cited, not re-proved:**

* Agler's theorem on the bidisc, in the Hilbert-space form of Section 2.
* The power-series expansion of a holomorphic Hilbert-space-valued map on D^2.

**INFERRED / trusted infrastructure:**

* The judge's checker relies on FLINT's `fmpz_mat.fflu` returning, when the permutation is the
  identity, U[k,k] = the (k+1)-th leading principal minor. This is Bareiss's property of
  fraction-free elimination. It was spot-checked against direct determinants on 200 random
  symmetric matrices, PD and indefinite.
* The other three checkers use a different PD method, so a FLINT fflu bug alone could not cause
  a false ACCEPT across all of them.
* Correctness of python-flint integer arithmetic and of Python's `fractions`/`math.isqrt`.
* No Lean formalisation. No human has reviewed the checkers.

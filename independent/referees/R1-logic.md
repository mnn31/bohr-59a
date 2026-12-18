# R1, logic referee report: 59a, claim K_2 >= 151412639/500000000 = 0.302825278

Referee: R1 (logic). Inputs read: `CANDIDATE/` (STATEMENT.md, README.md, PROOF.md, SHA256SUMS,
judge_verify.py, verify_sparse.py, logs/), and the page `constants/59a.md`. No lane notes or other
verifiers' files were read.

**Verdict: PASS WITH CHANGES.** The chain from the page's definition to the bound is correct. I
re-derived every step that PROOF.md marks as proved and found no gap that affects the bound.
The requested changes are a typo, a missing citation detail, and making explicit a few
assumptions that are used but not stated (listed in section C). None of them changes the
inequality.

## A. Step-by-step check

| PROOF.md step | status | notes |
|---|---|---|
| Statement: page definition K_2 = sup{r : ||f_r||_1 <= 1 for all f in S_2}; showing r0 lies in the set gives K_2 >= r0 | VERIFIED | Matches the page word for word (open disc D, holomorphic on D^2). The argument does not need the set to be an interval. |
| §0 J_i, D_i, (J_i^* X J_i)[a,b] = X[a+e_i,b+e_i] (0 if outside I), (J_i G J_i^*)[a,b] = G[a-e_i,b-e_i] | VERIFIED | Recomputed from (J_i)[a,b] = [a = b+e_i]. I is downward closed, so a-e_i is in I. D_i(X^T) = D_i(X)^T holds because J_i is real. |
| §1 rotations: a = f(0) in [0,1), then z_j -> e^{i psi_j} z_j makes H_{e_1}, H_{e_2} >= 0 | VERIFIED | There are two independent phases for two coefficients, and a variable rotation does not change f(0). Every |f_alpha| is unchanged. |
| §1 Re H > 0 | VERIFIED, with typo | The text says "Re(1-f) > 1-|f|". It should say ">=" (equality holds where f is real and >= 0). The conclusion Re(1-f) >= 1-|f| > 0 is still correct. |
| (1.1) ||f_r||_1 = a + (1-a) sum_{n>=1} r^n ||H_n||_1 | VERIFIED | f_0 = a >= 0, and f_alpha = -(1-a)H_alpha for alpha != 0. All terms are nonnegative, so the sum can be grouped by degree (the value may be +inf a priori; the argument only bounds it). |
| Goal => ||f_r||_1 <= a + (1-a)(B+T) < 1 | VERIFIED | Uses 1-a > 0 and B+T < 1. |
| §2 Agler's theorem with holomorphic u_i | CITED, not checked by me | See C1. The holomorphy of u_i is needed for the expansion step. Positive kernels alone do not give it; it comes from the transfer-function realization, which is part of the standard theorem. |
| §2 g = (H-1)/(H+1), \|g\| < 1, H = (1+g)/(1-g) | VERIFIED | \|H-1\| < \|H+1\| holds iff Re H > 0. |
| (2.1) H(z) + conj H(w) = 2(1 - g(z) conj g(w)) / ((1-g(z))(1-conj g(w))) = sum_i (1 - z_i conj w_i) <v_i(z), v_i(w)> | VERIFIED | Expanded the numerator by hand. With v_i = sqrt2 u_i/(1-g) and the inner product linear in its first slot, this gives the factor 2/((1-g(z)) conj(1-g(w))). The function 1-g never vanishes. |
| Vector-valued expansion and absolute convergence | CITED (standard) | Cauchy estimates on a smaller polydisc give ||c_alpha|| <= M_rho rho^{-\|alpha\|}, which yields absolute, locally uniform convergence. |
| G_i = (<c_a, c_b>)_{a,b in I} is Hermitian PSD | VERIFIED | A finite Gram matrix. |
| Coefficient comparison, giving (2.2) E = sum_i (G_i - J_i G_i J_i^*) | VERIFIED | Both sides are holomorphic in (z, zeta = conj w) on D^2 x D^2, so the coefficients are unique (see C3). LHS coefficient: [b=0]H_a + [a=0]conj H_b, with E[0,0] = 2. RHS: gamma_{ab} - gamma_{a-e_i,b-e_i}. Because I is downward closed, the truncation to I is exact with no error term. |
| Lemma 3 (weak duality) | VERIFIED | tr(ZE) = -sum_i tr(D_i(Z) G_i) <= 0 by cyclicity and tr(PSD·PSD) >= 0. Direct expansion: tr(ZE) = 2Z[0,0] + sum (Z[alpha,0] E[0,alpha] + Z[0,alpha] E[alpha,0]) = -B + Re sum lambda_alpha conj H_alpha. This needs Z Hermitian, so Z[0,alpha] = conj Z[alpha,0]. |
| §4 data and hypotheses (H3a), (H3b), (H4) | VERIFIED as logic | Count check: 153 - 3 = 150 values of m. |
| Lemma 4 (sparse cube step) | VERIFIED | Using (H3a), x^* Dm x = x_R^* S x_C. Testing C at v = (x_R ; u x_C) gives the claim exactly. A real symmetric PD matrix is Hermitian PSD over C. Rd and Cd may overlap, because v is an arbitrary vector. No repeated indices are needed only so that E_R and E_C are embeddings; the checkers enforce this. |
| Corollary: Z(u) Hermitian, border, D_i(Z(u)) >= M_i > 0 | VERIFIED | Z(u)[m,0] = r^{\|m\|} u_m/2, because Z_{m'}[m,0] = [m=m']/2 and Z_{m'}[0,m] = 0 (row 0 is zero). Z_m[0,0] = 0, so Z(u)[0,0] = -B/2. Uses r^{\|m\|} > 0 and linearity of D_i. |
| §5 (5.1) | VERIFIED | Re(u_m conj H_m) = \|H_m\|, and H_{e_i} >= 0 handles the fixed border r/2. The case H_m = 0 (u_m = 1) contributes 0. |
| Lemma 6a (Carathéodory, \|c_n\| <= 2) | VERIFIED | Standard Fourier/Herglotz argument; reproduced. |
| Lemma 6b (\|\|H_n\|\|_1 <= 2 sqrt n) | VERIFIED | t -> H(t zeta) with \|t zeta_j\| < 1. Grouping by degree is valid by absolute convergence. Wrapping a_n v^n onto a_0 with matching arguments gives \|b_0\| = \|a_0\| + \|a_n\|. Then discrete Parseval and Cauchy-Schwarz. The case n = 1 also holds; only n >= 17 is used. |
| §6 tail T = 2 sum_{n>=17} sqrt(n) r^n | VERIFIED independently | My own Arb computation at 300 bits: terms n = 17..1999, plus the remainder for n >= 2000 bounded by the ratio sqrt(1+1/2000)·r. This gives T = 1.8136418151679817210e-8 (± 4e-95, remainder < 1e-1035), which agrees with all three values in PROOF.md. |
| §7 1 - B - T > 0 | VERIFIED independently | 2^59 - 576460740430463617 = 11872959871, so 1 - B = 2.0596e-8. Arb gives 1 - B - T = 2.45988406587e-9 > 0. |
| Comparison with records | VERIFIED | 151412639·6938 = 1050500889382 > 1050500000000 = 2101·5·10^8. Upper record minus r0 = 1.49e-9 > 0. |

## B. Checkers against hypotheses (logic of what is checked, not a full code audit)

Read `judge_verify.py` and `verify_sparse.py` and checked them against (H3a), (H3b), (H4) and the
structural conditions:

* **D_i**: both checkers implement (J_i^T X J_i)[a,b] = X[a+e_i, b+e_i] when both shifts lie in I, and 0 otherwise, minus X. This is the truncated convention that (2.2) needs. VERIFIED by reading.
* **Border**: Z0 must be symmetric with a stored border of 0. The exact border -B/2 and r/2 is inserted as rationals. Z_m has row 0 = 0 and column 0 = e_m/2, and both checkers reject index 0 in stored entries. VERIFIED by reading.
* **Direction 2**: D_2(Z_m) is computed from Z_m itself. Only (Rd, Cd, P, Q) are taken from the swap image, and the same data is subtracted in M_2. Lemma 4 allows any data, so this is sound. VERIFIED by reading.
* **(H3a)**: every nonzero of D_i(Z_m) is required to lie in Rd x Cd. In the judge's checker this is a dense check over all N^2 entries.
* **(H4)**: r^{\|m\|} is applied exactly. The judge scales by 2 S q^K with factor 2 p^{\|m\|} q^{K-\|m\|}, which I rederived. Lane C uses Fraction r**deg.
* **PD methods**: Sylvester via Bareiss minors with identity permutation required (judge), and an integer Gram residual plus strict diagonal dominance (lane C). The Gram-residual argument 2^{2t}A_s = R + 2^{sh} LL^T, with R strictly diagonally dominant and a positive diagonal, implies A_s is PD, and hence A is PD by positive diagonal congruence. Both methods are sound.
* **Run**: I re-ran `python3 -I verify_sparse.py k16_r302825278.json`: ACCEPT, 302 PD blocks, slack [2.459884066e-9 +/- 1.3e-19], 8 s. I checked the SHA-256 of all 5 listed files: OK. I did not re-run `judge_verify.py` or the lane-A and lane-B checkers. Their ACCEPTs are taken from `logs/` and are INFERRED for this report.
* **Sanity (not proof)**: For the page's extremal family H = 1 + 2h_theta at theta* = 0.683834403630715..., I get a degree-<=16 partial sum at r0 of W = 0.99999997809937318 < B, with B - W = 1.304e-9 (mpmath, 40 digits). This matches PROOF.md §8. Here \|\|H_n\|\|_1 <= 2 sqrt n holds, e.g. 6.24 <= 8 at n = 16.

## C. Hidden or under-stated assumptions, and requested changes

1. **Agler's theorem, holomorphic form (cited).** §2 needs the u_i to be *holomorphic* Hilbert-space-valued maps, not just Kolmogorov factors of positive kernels. This holds via the transfer-function (unitary colligation) realization f = A + BΔ(I - DΔ)^{-1}C, where u(z) = (I - DΔ(z))^{-1}C. PROOF.md says the theorem number was not re-checked. *Change:* cite the realization form explicitly, with the theorem number from Agler-McCarthy (2002) or from Agler (1990). I did not check the book (INFERRED: standard).
2. **Typo** in §1: "Re(1 - f) > 1 - \|f\|" should be ">=".
3. **Coefficient uniqueness**: (2.2) compares coefficients of z^a conj(w)^b. The justification is that both sides define the same holomorphic function of (z, zeta) on D^2 x D^2 with zeta = conj w, so the coefficients of the 4-variable power series are unique. PROOF.md says only "absolutely convergent double power series". *Change:* add one sentence.
4. **Hermitian Z in Lemma 3**: Lemma 3 uses Z[0,alpha] = conj Z[alpha,0]. It holds for Z(u) because Z0 is symmetric and checked, and because u Z_m + conj(u) Z_m^T is Hermitian. This is stated; no change needed.
5. **Index lists without repetition**: needed so that x_R^* P x_R = x^* E_R P E_R^T x. Stated and checked; no change.
6. **Rounding directions**: r and B are exact rationals and all matrix data are exact integers over 2^60. The only non-exact quantity is T, and it is used only as an upper bound (my bound and the three in PROOF.md). There is no rounding in the wrong direction.
7. **Trusted computation**: the PD claims for the 302 matrices rest on code. I re-ran only lane C's checker. The judge's float-free checker is cleaner and independent, but I did not re-run it. The computational referee should re-run it, or an own implementation, before the PD claims are recorded as verified by a second party.
8. **Wording**: STATEMENT.md says "exact slack 1 - B - T >= 2.459884e-9". T is an upper bound, so this is a lower bound on the slack, which is correct as written (">="). Fine.

## D. VERIFIED vs INFERRED (this referee)

* VERIFIED by my own derivation: §0, §1 (with the typo), (2.1), (2.2) given the cited expansion, Lemma 3, Lemma 4, the Corollary, (5.1), Lemmas 6a and 6b, §7 logic.
* VERIFIED by my own computation: the SHA-256 sums, r and B as stored in the JSON, r0 > 2101/6938, r0 < the upper record, T (independent Arb), 1 - B - T = 2.4599e-9, a re-run of lane C's checker (ACCEPT), and the extremal sanity value.
* CITED, not checked: Agler's theorem in holomorphic Hilbert-space form; the vector-valued power-series expansion.
* INFERRED from logs: the ACCEPTs of judge_verify.py (Bareiss/Sylvester) and of the lane-A and lane-B checkers; FLINT fflu semantics.

No failing step was found.

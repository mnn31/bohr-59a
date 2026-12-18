# C_59 (Bohr radius of the bidisc): lower bound K_2 >= 151412639/500000000 = 0.302825278

Author: Manan Gupta. Date of the result: 15 Dec 2026.

Search and verification assisted with Claude (Anthropic).

## Statement

Let S_2 be the set of holomorphic f : D^2 -> D (open unit disc), write f(z) = sum_alpha f_alpha z^alpha
and |alpha| = alpha_1 + alpha_2, and let K_2 = sup { r > 0 : sum_alpha |f_alpha| r^|alpha| <= 1 for all
f in S_2 } (the page's definition, constants/59a.md). Then for r0 = 151412639/500000000 and every f in S_2

    sum_alpha |f_alpha| r0^|alpha| < 1,    hence    K_2 >= 151412639/500000000 = 0.302825278.

Precise statement: `STATEMENT.md`. Full proof: `PROOF.md`.

Record on the page now (refreshed 18 Dec 2026, upstream `main` at `965c866`): lower bound
`0.302825260034*` [NW2026-59b] (17 Dec 2026, degree 14). Increase: 1.80e-8, in the eighth decimal.
The page's upper record is `0.3028252794909875948...*` [Tir2026-59a]; the new bound is 1.49e-9 below it,
so it closes 92.3% of the remaining gap (1.946e-8 before, 1.49e-9 after).

History: when this certificate was made (15 Dec 2026) the page's record was `2101/6938 = 0.302825021620*`
[Du2026-59a] and the gain was 2.56e-7. Since then [Kaw2026-59a] (degree 12, 15 Dec), [NW2026-59a]
(16 Dec) and [NW2026-59b] (degree 14, 17 Dec) were merged. This certificate was computed on 15 Dec 2026 without
using any of them; it still beats all three, but the margin is now 1.80e-8.

## What kind of improvement this is

A same-method improvement, not a new method. The argument is the truncated Agler-Herglotz SDP with the
matrix-cube certificate of [AF2026] (degree 5), [Kir2026] (degree 10), [Du2026-59a] and [Kaw2026-59a]
(degree 12) and [NW2026-59b] (degree 14), run at
total degree 16. The one structural change is that the cube blocks are sparse: the block for a monomial m
and a direction i lives only on the rows and columns where D_i(Z_m) is nonzero (Lemma 4 of `PROOF.md`; it
is the dense matrix-cube step with P and Q padded by zeros). That makes degree 16 cheaper to solve than a
dense degree 13.

Honest size:

- The gain over the current record [NW2026-59b] is in the eighth decimal (1.80e-8). The method has a ceiling at each degree: the page's explicit extremal
  family is feasible for the primal problem, so no certificate of this type (degree K truncation plus
  Newman's tail) can pass r_16 = 0.3028252787 at degree 16 or r_18 = 0.3028252794 at degree 18. This
  certificate is 7e-10 below its own degree-16 ceiling and within 2e-10 of its own feasibility edge
  (r + 2e-10 with the same data is rejected).
- A degree-18 run of the same method would beat this bound. Nothing here bears on the true value.
- Two earlier public, unrefereed manuscripts claim the exact value K_2 = 0.3028252794909875948... (the
  page's upper record), with a lower bound above r0: jiuxun9x (3 Dec 2026, self-described as tentative)
  and intern233 (7 Dec 2026, with a claimed Lean formalization). Neither is recorded on the page as a lower
  bound. This certificate does not use them and does not confirm them. If either is correct, the
  statement K_2 >= r0 is not new mathematics; what is new is a checkable certificate for a page record.
- [Du2026-59a] (degree 12) has a Lean 4 proof. This one does not: it is an exact computational
  certificate checked by programs, with two cited analytic theorems.

## From the data to the bound

1. Reduction (PROOF.md Section 1). Rotate so that a = f(0) is in [0,1) and the two linear coefficients
   are real and nonnegative; put H = (1-f)/(1-a). Then Re H > 0, H(0) = 1 and
   ||f_r||_1 = a + (1-a) sum_{n>=1} r^n ||H_n||_1. It suffices to show sum_{n>=1} r0^n ||H_n||_1 < 1.
2. Agler decomposition (Section 2, cited). Agler's theorem on the bidisc, which covers every Schur function
   by Ando's inequality, applied to g = (H-1)/(H+1), gives Gram matrices G_1, G_2 (PSD) with
   E = sum_i (G_i - J_i G_i J_i^*) on the 153 monomials of degree <= 16, exactly.
3. Weak duality (Section 3). For Hermitian Z with border (-B/2, lambda/2) and D_i(Z) = J_i^* Z J_i - Z PSD,
   Re sum lambda_alpha conj(H_alpha) <= B.
4. Matrix cube (Section 4). The certificate gives Z0 and, for each of the 150 monomials m with
   2 <= |m| <= 16, a matrix Z_m and per direction an index pair (Rd, Cd) and matrices P, Q. If every cube
   block [[P, D_i(Z_m)[Rd,Cd]], [., Q]] is positive definite and both main matrices
   M_i = D_i(Z0) - sum_m r^|m| (P and Q embedded) are positive definite, then Z(u) satisfies step 3 for
   every choice of phases u_m, which gives sum_{n<=16} r0^n ||H_n||_1 <= B.
5. Tail (Section 6, proved). Caratheodory's bound on slices and discrete Parseval give
   ||H_n||_1 <= 2 sqrt(n), so the degrees n >= 17 add at most T = 2 sum_{n>=17} sqrt(n) r0^n < 1.8137e-8.
6. With B = 576460740430463617/2^59 = 0.99999997940370 the slack is 1 - B - T >= 2.4599e-9 > 0.

## Files

- `STATEMENT.md`, `PROOF.md`: the claim and the complete argument.
- `certificate/k16_r302825278.json`: the certificate (format `laneC-sparse-v1`, 7.8 MB; K = 16,
  r and B as exact rationals, all matrix entries integers over 2^60). SHA-256
  `59ffae2db3024509d2844cfefed79fb56de13fd0dfc115e952d8954bd6f573ef`. `certificate/SHA256SUMS`.
- `verifier/verify_sparse.py`: the fast exact checker (power-of-two congruence, float Cholesky rounded to an
  integer L, exact integer residual shown strictly diagonally dominant, exact LDL^T fallback; tail in Arb).
- `verifier/judge_verify.py`: a float-free checker written from the proof (Sylvester: all leading principal
  minors positive, read from fraction-free LU with the identity permutation required; dense support check;
  rational tail).
- `verifier/crosscheck_laneA/`: a third checker (Gram residual with fraction-free LU fallback) and the
  converter to its dense format.
- `verifier/controls.py`: 17 red controls. `verifier/run.sh`: the one-command check.
  `verifier/run_bundle.log`: that run from this folder. `verifier/logs/`: the earlier runs.
  `verifier/SHA256SUMS`.
- `independent/reimpl/`: a re-implementation written only from STATEMENT.md, PROOF.md and the data
  (interval LDL^T in MPFR with directed rounding, its own tail bound, its own controls).
  `independent/R2-arb/`: the numerics referee's checker (LDL^T in Arb ball arithmetic), tamper tests and
  extremal searches. `independent/referees/`: three referee reports. See `independent/README.md`.
- `RERUN_18DEC.md` and `rerun_18dec/`: the 18 Dec 2026 re-run of every checker from scratch.
- `NOVELTY.md`: priority check. `TABLE_EDIT.md`, `upstream.patch`, `PR_BODY.md`: the upstream edit;
  `upstream_check_pages.log`: the repository's own page checks on the patched checkout.

## How to check

    sh verifier/run.sh
    FULL=1 sh verifier/run.sh
    python3 -I independent/reimpl/indep_check.py certificate/k16_r302825278.json --workers 2

Expected: `ACCEPT`, `ALL 17 CONTROLS AS EXPECTED` and `RESULT: PASS` from the first (about 3 minutes);
with `FULL=1` also `ACCEPT: K_2 >= 151412639/500000000 (302 PD matrices, ...)` from the float-free checker
and `ALL CHECKS PASSED` from the lane A checker (the whole `FULL=1` run took 11 minutes here); `RESULT: ACCEPT` from the third
(about 1 minute on 2 cores). Logs of these runs from this folder: `verifier/run_bundle.log` and
`independent/reimpl/logs/run_bundle.log`. Needs Python 3 with numpy and python-flint 0.9.0, and gmpy2 for
the re-implementation. Do not run with `python -O`.

## What was checked, and by what

- Positive definiteness of the 300 cube blocks and the 2 main matrices, by five separately written exact
  checkers with different methods: integer Gram residual with diagonal dominance (`verify_sparse.py`);
  Sylvester minors from fraction-free LU with no floating point at all (`judge_verify.py`); Gram residual
  with fallback on a dense embedding (lane A); interval LDL^T in MPFR with directed rounding
  (`independent/reimpl`); LDL^T in Arb ball arithmetic (`independent/R2-arb`). All ACCEPT. The smallest
  pivot to diagonal ratio of any block is 7.4e-12, far above the 256-bit working precision.
- The support condition (D_i(Z_m) vanishes outside Rd x Cd), the border and symmetry conditions and integer
  types, by every checker, in both directions, with D_2(Z_m) built from Z_m itself.
- The tail, by four routes (Arb with a concavity remainder, exact rationals with a ratio remainder, exact
  rationals by AM-GM, mpmath): T = 1.81364181517e-8, slack 2.45988406587e-9.
- Red controls rejected: r + 2e-9 and r + 2e-10 with the same data, r at the upper record, B - 1e-9,
  B + 3e-9, a negative P diagonal entry, a float in P, a Z_m entry off the declared support or raised by
  1/4, a dropped or duplicated block, a negative index, a Z0 entry +1/8, an asymmetric Z0, a nonzero stored
  border, a wrong K, all cube diagonals lowered by 2e-9, every Q scaled by 0.99.
- Sanity, not proof: for the page's extremal family the degree-16 partial sum at r0 is
  0.99999997809937 <= B (gap 1.3e-9); a search over unitary colligations of sizes 2 to 4 (96 runs) found
  nothing closer to B.
- Three referees (logic; numerics and adversarial; sources and novelty): PASS WITH CHANGES, PASS, PASS
  WITH CHANGES. All requested changes are made (`independent/README.md` lists them).

## What was not done

- No check by a human mathematician and no replay by a second party. All reviews above were produced in
  the same assisted workflow as the result. The bound should carry the asterisk.
- No Lean formalization. Agler's theorem on the bidisc (with Ando's inequality) and the power-series
  expansion of a holomorphic Hilbert-space-valued map are cited, not re-proved; the theorem numbers in
  Agler and McCarthy's book were not re-checked.
- The trust base is Python integers and fractions, python-flint 0.9.0 (FLINT and Arb) and gmpy2 (MPFR).
  The five checkers use different positive-definiteness methods, so a single library bug would not give a
  false ACCEPT in all of them.
- The exact-value claims of jiuxun9x and intern233 were not checked.

## How the certificate was found

The sparse SDP at degree 16 (about 2.2e5 variables; cube blocks of size at most 140) was solved with SCS,
first with adaptive scaling and then with a warm restart at a fixed scale (about 45 minutes). The interior
of Z_m was restricted to rows a <= m with |m| - |a| <= 2 and columns of degree <= 17 - |m|, a pattern that
loses nothing measurable against the full SDP at low degree. The solution was rounded to integers over
2^60, the diagonal blocks were padded, and the 153 x 153 main matrix was re-optimised with Clarabel at
r = 151412639/500000000. Nothing in the proof depends on how the data were found; the exact checkers above
are the proof.

## References

- [AF2026] B. Abi-Farah, Certified lower bound K_2 >= 0.3024 for the Bohr radius of the bidisc, Zenodo,
  25 Nov 2026, doi:10.5281/zenodo.24530633.
- [Kir2026] W. Kirschenman, Certified degree-10 lower bound for the bidisc Bohr radius, 26 Nov 2026.
- [Du2026-59a] G. Du, Degree-12 Agler-SDP Lean 4.36.0 lower bound (2101/6938) for the bidisc Bohr radius,
  Dec 2026.
- [Feng2026g] K. Feng, An exact rational upper bound for the bidisc Bohr radius, 7 Dec 2026.
- [Kaw2026-59a] R. R. Kawane, Certified degree-12 Agler-Herglotz lower bound (K_2 >= 7471/24671) for the
  bidisc Bohr radius, 15 Dec 2026.
- [NW2026-59a] D. Wright (NIGHTFALL), A lower bound for the bidisc Bohr radius by transport of the
  degree-12 budget, 16 Dec 2026.
- [NW2026-59b] D. Wright (NIGHTFALL), A lower bound for the bidisc Bohr radius (degree 14), 17 Dec 2026.
- [Tir2026-59a] N. Tiruviluamala, A 60-digit exact rational upper bound for the bidisc Bohr radius,
  16 Dec 2026.
- J. Agler, On the representation of certain holomorphic functions defined on a polydisc, Oper. Theory Adv.
  Appl. 48 (1990), 47-66. T. Ando, On a pair of commutative contractions, Acta Sci. Math. (Szeged) 24
  (1963), 88-90. J. Agler and J. E. McCarthy, Pick Interpolation and Hilbert Function Spaces, GSM 44, AMS,
  2002.
- All page references as cited on https://teorth.github.io/optimizationproblems/constants/59a.html

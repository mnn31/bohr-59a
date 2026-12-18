# R2: numerics and adversarial referee, 59a candidate K_2 >= 151412639/500000000

**Verdict: PASS.** No failing step found. Two hardening notes, neither affecting soundness, are listed in Section 5.

Scope: I read only `CANDIDATE/` (STATEMENT.md, PROOF.md, README, the certificate, the three checkers,
from_laneC.py, logs) and `constants/59a.md`. Lane B's checker (`../B-verifier`) is outside CANDIDATE, so I
did not read or re-run it. My work files are in `verify/R2-numerics/`.

## 1. Re-runs of the provided checkers (VERIFIED, this session)

Certificate SHA-256 `59ffae2d...73ef`. `sha256sum -c SHA256SUMS` gives OK for all 5 files.

| checker | result | time |
|---|---|---|
| `verify_sparse.py` (lane C) | ACCEPT, 302 PD, slack [2.459884066e-9 +/- 1.3e-19] | 10 s (`laneC.log`) |
| `judge_verify.py` (judge) | selftest OK; ACCEPT, 302 PD matrices, 1-B-T >= 2.459884e-9 | 259 s (`judge.log`) |
| `from_laneC.py` + `check_cert.py` (lane A) | ALL CHECKS PASSED, 300 blocks + 2 LMIs, slack 2.459884e-9 | 573 s (`laneA.log`) |

## 2. Independent re-implementation, using a different PD method (VERIFIED)

I wrote `r2_arbcheck.py` from PROOF.md Sections 0 to 7. It does the following:

* It parses the JSON with strict `type(v) is int` checks.
* It builds D_i(Z_m) sparsely from Z_m itself in both directions. For direction 2 it uses the swap
  images of the stored Rd/Cd/P/Q for sw(m), as the proof prescribes.
* It checks the support condition (H3a), the column-0/row-0 structure, the Z0 border and symmetry.
* It assembles M_i exactly. The integer scale is 2·2^60·q^16·den(B).
* It proves PD by **LDL^T in Arb ball arithmetic**: 256 bits for the blocks, 2048 bits for M_i. A matrix
  passes only if every pivot ball is strictly positive. Zero-skipping uses `is_zero()`, which is true only
  for an exact zero. I first had `!= 0`, which is unsound for balls; I found and fixed this before the run.
* It bounds the tail in Arb with its own ratio-test remainder, J = 517.

Result: **ACCEPT**. All 300 cube blocks and M_1, M_2 are PD.

* The smallest block pivot/diagonal ratio is 7.4e-12, so the blocks are tight but far from the precision limit.
* M_1 min pivot/diagonal is 3.0e-3; M_2 is 1.4e-3.
* T = [1.81364181517e-8 +/- 2e-20] and slack = [2.45988406587e-9 +/- 4e-21].

This PD method (ball LDL) differs from all three lane methods: Gram residual plus diagonal dominance,
FLINT fflu/Sylvester, and congruence with fflu fallback. It also shares no code with them. Its own
self-test agrees with exact determinants on 300 random small matrices and rejects a singular rank-1 case.

Independent tail value (mpmath nsum, 40 digits): T = 1.81364181516798e-8, 1 - B - T = 2.459884066e-9.
This matches all checkers.

Exact comparisons (Fraction):

* r0 - 2101/6938 = 2.5638e-7 > 0.
* r0 < 0.3028252794909875948218 (gap 1.49e-9).
* B = 576460740430463617/2^59 matches STATEMENT.md.

## 3. Audit of the checkers for non-rigorous steps

* **verify_sparse.py.** Floats are only hints. The Cholesky factor is rounded to integers L, and the exact
  integer residual 2^{2t}A' - 2^sh L L^T must be strictly diagonally dominant with positive diagonal. That
  makes the residual PD, so A' and A are PD (A' = Lam A Lam with Lam a power-of-two diagonal is a
  congruence). The float `lam<0` branch only rejects. The exact LDL fallback is correct; it was never used.
  The tail uses Arb with a correct concavity remainder: sum_{k>=0} r^{J+k} sqrt(J)(1+k/2J) =
  sqrt(J) r^J (1/(1-r) + r/(2J(1-r)^2)). There is no midpoint evaluation and no grid.
* **judge_verify.py.** It is float-free and uses Bareiss with the identity permutation (a row exchange
  means reject), so U[k,k] are the leading minors. Its tail is rational with upward rounding (isqrt+1,
  floor+1, r^n rounded up). The remainder ratio sqrt(1+1/J)·r < 1 is asserted.
* **check_cert.py (lane A).** It uses the exact integer residual F = 2^{2t}Xs - W·Li·Li^T, which must be
  diagonally dominant, with a W >= 1 integer. Otherwise it falls back to fflu with the identity
  permutation. Its tail uses a Jensen remainder, sum_{n>=J} sqrt(n) r^n <= r^J/(1-r)·sqrt(J + r/(1-r)),
  which is valid by concavity. from_laneC.py pads the complementary diagonal with +1 unit. M_i is then
  re-verified with that padding included, so the check stays sound.
* **Wrong rounding direction / missing tails.** None found. Truncation at K = 16 and the tail from n = 17
  are consistent in all four checkers and in PROOF.md §6. Identity (2.2) is exact on I×I, because a - e_i
  lies in I. So there is no truncation error that a checker should have included.

## 4. Adversarial tests

**Red controls on tampered JSON copies.** I ran lane C's checker and mine on each copy (`tamper.log`).
All 10 were rejected by my checker; lane C's rejected 9 and accepted one, for the benign reason in note 5a.

* r + 1e-9: both REJECT M_1.
* **r + 2e-10:** both REJECT. The judge's float-free checker also REJECTs it (`M_1: minor 153 <= 0`,
  `judge_tamper_r_up2e-10.log`). The certificate is therefore tight: r is within 2e-10 of its own
  feasibility edge. This is expected and is not a weakness.
* B - 1e-9: both REJECT M_1. B + 3e-9: both REJECT tail.
* Z0[5][5] + 2^-8: both REJECT M_1.
* A nonzero Z0 border entry, an entry smuggled into Z_m column 0, and a duplicate Z entry: all REJECT by assertion.
* A Z_m entry putting D_1(Z_m) outside Rd×Cd: both REJECT with a support violation.
* A negative P diagonal entry: both REJECT.
* A float in P: mine REJECTs (type check). Lane C's ACCEPTs; see note 5a.

**End-to-end float sanity of the Corollary.** I assembled Z(u) for u = 1 and for 5 random phase vectors
(`r2_zu.py`). Z(u) is Hermitian, and min eig D_i(Z(u)) is about 9.2e-6 to 9.5e-6 > 0 for i = 1, 2.

**Attempts to break B directly.** If any Herglotz H (Re H > 0, H(0) = 1) has
S16(H) = sum_{1<=n<=16} r0^n ||H_n||_1 > B, the certificate is wrong.

* *Explicit extremal family* H = 1 + 2h_theta (`r2_extremal.py`, mpmath, 40 digits).
  - At theta*, S16 = 0.99999997809937318, and B - S16 = 1.3043e-9.
  - Maximizing S16 over theta gives the same value, 1.3043e-9 below B.
  - The full sum through degree 200 is 1 - 7.86e-9 < 1, consistent with r0 < rho*.
  - Its actual degree >= 17 tail is 1.40e-8, compared with the Newman bound of 1.81e-8.
* *Colligation search* (`r2_search.py`, float64). I maximized S16 at r0 over
  H = c*(I+UΔ)(I-UΔ)^{-1}c with U in U(n), n = 2, 3, 4, all splits n1, and |c| = 1. This was 96 runs of
  Nelder-Mead followed by BFGS. The best value was 0.9999999780993758, B - best = 1.304e-9. Every run
  converged to the extremal value; none came closer to B.

These searches are evidence, not proof. They found no counterexample.

## 5. Hardening notes (not soundness defects)

a. `verify_sparse.py` coerces JSON numbers with `int(v)`. A non-integer value would be silently truncated,
   and the truncated matrix would be checked consistently (both the block and M_i use the same int). So
   this cannot cause a false ACCEPT of the stated mathematics, but the file it accepts is not literally
   the one stored. The shipped certificate contains only JSON integers (492,140 values checked), so this
   does not matter here. The judge's checker and mine enforce integer types.
b. All structural checks in all three lane checkers are `assert` statements. They would be disabled under
   `python3 -O`. `recheck.sh` and the README use `python3 -I` without -O, and -I ignores PYTHONOPTIMIZE,
   so the documented commands are safe.

## 6. VERIFIED vs INFERRED

* **VERIFIED (computation, this session):**
  - The SHA-256 sums.
  - The ACCEPT of three provided checkers.
  - The ACCEPT of my own independent Arb-LDL checker.
  - The tail value, by three routes: Arb, mpmath, and the rationals of the lane checkers.
  - The exact comparisons with the page records.
  - Rejection of all red controls by my checker and by lane C's, except the float-in-P case accepted by
    lane C (note 5a). Also the judge's rejection of r + 2e-10.
  - The extremal-family and colligation sanity bounds.
* **Checked by reading:**
  - The rigour of each checker's PD method and tail bound (Section 3).
  - PROOF.md Sections 3 to 5 (weak duality, Lemma 4, Corollary, phase choice) against what the checkers
    actually test, including that D_2 is built from Z_m itself.
* **INFERRED / not checked by me:**
  - Agler's theorem and the vector-valued power series expansion (cited in PROOF.md).
  - Correctness of FLINT/Arb and Python big-integer arithmetic.
  - Lane B's checker, which is outside my scope.

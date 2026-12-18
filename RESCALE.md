# Rescaling the degree-16 certificate to K_2 >= 0.302825278457

Observation due to Will Kirschenman (comment on teorth/optimizationproblems#1118, 18 Dec 2026). No new
solve: the certificate `certificate/k16_r302825278.json` is unchanged.

Let r = 151412639/500000000, s = 0.302825278457 > r, and a_n = ||H_n||_1 in the notation of PROOF.md.

1. Equation (5.1) gives sum_{n=1}^{16} a_n r^n <= B with B = 576460740430463617/2^59.
2. For n >= 1 write a_n s^n = (s/r) a_n r^n + a_n (s^n - s r^{n-1}). The second term vanishes for n = 1
   and is nonnegative for n >= 2 because s > r, so Lemma 6b (a_n <= 2 sqrt(n)) bounds it.
3. Hence

       sum_{n>=1} a_n s^n <= (s/r) B + sum_{n=2}^{16} 2 sqrt(n) (s^n - s r^{n-1}) + sum_{n>=17} 2 sqrt(n) s^n.

4. `verifier/rescale_check.py` evaluates the right side in exact rationals (rational upper bounds for
   2 sqrt(n) up to n = 30, then 2 sqrt(n) <= n + 1 and the closed form of sum_{n>=31} (n+1) s^n). It is
   below 1 with slack 1.61e-12, so by Section 1 of PROOF.md, ||f_s||_1 < 1 for every f in S_2 and
   K_2 >= 0.302825278457. The same script shows s = 0.302825278458 is not reached this way.

Section 1's normalisation (rotating so that f(0) and the linear coefficients are real and nonnegative)
does not depend on the radius, so it applies at s as well.

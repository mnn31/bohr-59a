# Independent re-implementation check: 59a candidate K_2 >= 151412639/500000000

Verifier role: independent re-implementation. Inputs read: `CANDIDATE/STATEMENT.md`, `CANDIDATE/PROOF.md`,
the certificate `CANDIDATE/k16_r302825278.json` (SHA-256 59ffae2d...f573ef, re-hashed) and the page
`constants/59a.md`. The lane checker, the judge checker and the lane-A crosscheck code were NOT opened.
The JSON layout was inferred from the data and PROOF.md sec. 4/8 (Z_m stored as sparse triples
[row, col, value] over 2^60 with row/col 0 empty, column 0 = e_m/2 inserted by the checker; Z0 with
zero border, border -B/2, r/2 inserted; direction 2 = swap image of the stored direction-1 data of sw(m)).

## Files
* `indep_check.py` - the checker. `python3 -I indep_check.py ../../CANDIDATE/k16_r302825278.json --workers 2`
  (about 50 s on 2 cores). `--control NAME` applies a perturbation (negative controls).
* `test_interval_pd.py` - unit test: interval LDL^T vs exact Fraction LDL^T on 300 random/singular/
  shifted matrices plus a Hilbert-type near-singular case (no false accept; 300/300 agree).
* `sanity_extremal.py` - informational: page family H = 1 + 2 h_theta* at r0.
* Logs: `run_main.log`, `run_controls.log`, `run_unit_tests.log`, `run_sanity_extremal.log`.

## Method (different from the other checkers)
* Exact integers / `fractions.Fraction` for all certificate algebra. D_i(X) = J_i^* X J_i - X computed by
  monomial-exponent arithmetic on sparse dictionaries (no J matrices).
* (H3a): every nonzero entry of D_i(Z_m) lies in Rd x Cd, checked for all 150 m and both i (300 cases),
  with D_2(Z_m) built from Z_m itself.
* (H3b), (H4): 300 cube blocks + M_1, M_2 (M_i scaled by an exact common denominator to an integer
  matrix, 512-bit entries). Positive definiteness by an **interval LDL^T elimination in MPFR (gmpy2)
  with directed rounding** at 256 bits: every interval encloses the exact rational Schur-complement
  entry, so positive lower ends of all pivots => all exact pivots > 0 => PD. No floats, no FLINT,
  no Bareiss, no Gram residual.
* Tail: T = 2 sum_{n>=17} sqrt(n) r^n bounded in closed form in exact rationals via AM-GM
  sqrt(n) <= (n + s^2)/(2s), s = 209/50, and the geometric-series identities:
  T <= 1.814085501e-8 (mpmath reference value of T: 1.813641e-8).

## Results
* Structural: K=16, d=2, monomial order, r = 151412639/500000000 > 2101/6938, B = 576460740430463617/2^59,
  Z0 integer symmetric with zero stored border, Z_m row/col 0 empty, no duplicates, Rd/Cd without
  repetition, P/Q integer symmetric of the right shapes: all PASS.
* (H3a) 300/300 PASS. PD: 302/302 PASS at 256 bits (smallest pivot/diagonal ratio 7.4e-12, in the
  m=(0,16)/(16,0) blocks; M_1, M_2 ratios 3.0e-3, 1.4e-3).
* 1 - B - T_upper = 2.4554e-9 > 0 (exact rational comparison). **ACCEPT**.
* Sanity: W16(r0) for H = 1 + 2 h_theta* is 0.999999978099373 <= B (B - W16 = 1.30e-9), matching PROOF.md sec. 8.

## Negative controls (all REJECT, `run_controls.log`)
| control | failing check |
|---|---|
| P_negdiag (one P diagonal entry made negative) | PD of C[(2,1),1] and its swap image C[(1,2),2] |
| Zm_offsupport (one extra Z_m entry) | (H3a) support, both directions |
| Z0_entry (+1/8 on Z0[e1,e1]) | PD of M_1, M_2 |
| B_down (B - 3e-9) | PD of M_1, M_2 |
| B_up (B + 3e-9) | final inequality 1 - B - T = -5.4e-10 |
| r_up (r + 2e-9, same data) | PD of M_1, M_2 |
| Q_scale (every Q times 0.99) | PD of all 300 cube blocks |

## VERIFIED vs INFERRED
VERIFIED (by my code): all hypotheses (H3a), (H3b), (H4), structural conditions, tail bound, B + T < 1,
r0 > 2101/6938. VERIFIED by reading: PROOF.md sections 1, 3, 4, 5, 6 (each step re-derived by hand,
including D_i(Z(u)) expansion, the column-0 bookkeeping in the Corollary, and the discrete-Parseval
Newman bound). Cited, not re-proved: Agler's theorem on the bidisc and the vector-valued power-series
expansion (PROOF.md sec. 2). Trusted infrastructure: gmpy2/MPFR directed rounding (unit-tested above),
Python integers/Fractions, numpy object-array loops running in the calling thread's gmpy2 context.

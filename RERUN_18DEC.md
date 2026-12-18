# Re-run of every checker, 18 Dec 2026

Fresh Python 3 virtual environment (gmpy2 2.3.2, python-flint 0.9.0, numpy 2.5.5, mpmath), every command
with `python3 -I`, on the certificate in this folder. Logs in `rerun_18dec/` (machine paths replaced by
`<scratch>`, `<bundle>`, `<tmp>`).

| check | command | result | log |
| --- | --- | --- | --- |
| SHA-256 of certificate and verifier files | `sha256sum -c` in `certificate/` and `verifier/` | all OK; certificate `59ffae2d...f573ef` | `run_full.log` |
| fast exact checker (integer Gram residual, Arb tail) | `verifier/verify_sparse.py` | ACCEPT, 302 PD blocks, slack 1 - B - T = 2.459884066e-9 | `run_full.log` |
| 17 red controls | `verifier/controls.py` | ALL 17 CONTROLS AS EXPECTED (unmodified accepted, 16 tampered copies rejected, including r + 2e-9 and r at the upper record) | `run_full.log` |
| float-free checker (Sylvester minors by fraction-free LU) | `verifier/judge_verify.py` | ACCEPT, 302 PD matrices | `run_full.log` |
| lane A checker on the dense embedding | `verifier/crosscheck_laneA/` | ALL CHECKS PASSED, 300 cube blocks + 2 main LMIs | `run_full.log` |
| re-implementation from the proof (interval LDL^T in MPFR, 256 bits) | `independent/reimpl/indep_check.py --workers 4` | RESULT: ACCEPT, 302 of 302 PD, 1 - B - T_upper = 2.4554e-9 | `reimpl.log` |
| its 7 negative controls | `--control NAME` | all 7 REJECT | `reimpl_controls.log` |
| its unit test (interval vs exact LDL^T) | `test_interval_pd.py` | agrees, no false accept | `reimpl_unit.log` |
| Arb ball-arithmetic checker | `independent/R2-arb/r2_arbcheck.py` | ACCEPT, 300 blocks + 2 main LMIs, slack [2.45988406587e-9 +/- 4.45e-21] | `arb.log` |

Comparison with the current page record, in exact rationals:
151412639/500000000 - 5202498353/2^34 = 1.79657033e-8 > 0 ([NW2026-59b]).

Five separately written checkers, all ACCEPT. All were written in the same assisted workflow; none is a
replay by a second party.

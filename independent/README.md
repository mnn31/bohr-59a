# Independent checks and reviews

Everything here was produced in the same assisted workflow as the result, by separate agents that did
not share code with the main verifiers. None of it is a replay by a second party.

| folder | what it is | how to run (from the bundle root) | bundle run |
| --- | --- | --- | --- |
| `reimpl/` | Re-implementation written only from STATEMENT.md, PROOF.md and the data file, without opening any of the checkers in `verifier/`. Exact integers and fractions for all certificate algebra; D_i computed by exponent arithmetic on sparse dictionaries; positive definiteness by interval LDL^T in MPFR (gmpy2) with directed rounding at 256 bits; the tail bounded in exact rationals by AM-GM; seven negative controls; a unit test of the interval LDL^T against exact LDL^T. See `reimpl/README.md`. | `python3 -I independent/reimpl/indep_check.py certificate/k16_r302825278.json --workers 2` (about 1 minute); controls with `--control NAME`; unit test with `(cd independent/reimpl && python3 test_interval_pd.py)` | `reimpl/logs/run_bundle.log`, `reimpl/logs/run_controls_bundle.log`, `reimpl/logs/run_unit_and_sanity_bundle.log` |
| `R2-arb/` | The numerics referee's own checker `r2_arbcheck.py`: LDL^T in Arb ball arithmetic (256 bits for the blocks, 2048 bits for the main matrices; a pivot passes only if its ball is strictly positive), its own tail bound. Also `r2_tamper.py` (ten tampered copies), `r2_extremal.py` (the page's extremal family), `r2_search.py` (96 searches over unitary colligations of sizes 2 to 4 for an H that beats B; none found) and `r2_zu.py` (float check of D_i(Z(u)) for random phases). | `python3 -I independent/R2-arb/r2_arbcheck.py certificate/k16_r302825278.json` (about 6 s) | `R2-arb/logs/r2_arbcheck_bundle.log` |
| `referees/` | Three referee reports: `R1-logic.md` (every step of PROOF.md re-derived; PASS WITH CHANGES), `R2-numerics.md` (reruns of all checkers, the Arb re-implementation, code audit, adversarial tests; PASS with two hardening notes), `R3-sources.md` (definition, citations, novelty; PASS WITH CHANGES). | | |

## How the requested changes were handled

All changes requested by the referees are made; none changes the claim or the certificate (its SHA-256 is
unchanged).

- R1, item 1 and R3, item 2 (Agler citation): PROOF.md Section 2 now cites Agler (1990) for the
  Schur-Agler class, Ando (1963) for the fact that on the bidisc this is the whole Schur class, and
  Agler and McCarthy, GSM 44, Chapters 10 and 11, for both; it states the transfer-function realization
  and derives from it that the u_i are holomorphic. The theorem numbers in the book are still not
  re-checked, and PROOF.md says so.
- R1, item 2 and R3, item 3 (typo): "Re(1 - f) > 1 - |f|" is now "Re(1 - f) >= 1 - |f|".
- R1, item 3 (coefficient uniqueness): PROOF.md now says that both sides of (2.1) define the same
  holomorphic function of (z, zeta) with zeta = conj w on D^2 x D^2, so their power-series coefficients
  agree.
- R1, item 7 (re-run the float-free checker): done by R2 and again from this bundle
  (`verifier/run_bundle.log`).
- R2, note a (silent integer coercion in `verify_sparse.py`): the checker now rejects any stored value that
  is not a JSON integer, any duplicate cube entry and any index outside 0..N-1. The certificate passes
  unchanged; new controls (a float in P, a duplicated block, a negative index) are rejected
  (`verifier/controls.py`).
- R2, note b (`assert` statements): every documented command uses `python3 -I` without `-O`, and the
  README says not to run with `-O`.
- R3, item 1 (novelty wording): STATEMENT.md, README.md, NOVELTY.md and PR_BODY.md now say "best lower
  bound recorded on the page or in any open pull request" and name the two unrefereed exact-value claims
  (jiuxun9x, 3 Dec; intern233, 7 Dec) as neither used nor confirmed.
- R3, side note (the page's summary range still showed [Kir2026]'s value): the patch updates it.

## Paths in the reports

The reports were written against the working folders, which map to this bundle as follows:
`CANDIDATE/STATEMENT.md`, `CANDIDATE/PROOF.md` -> `STATEMENT.md`, `PROOF.md` (before the changes above);
`CANDIDATE/k16_r302825278.json` -> `certificate/`; `CANDIDATE/verify_sparse.py`, `judge_verify.py`,
`recheck.sh`, `crosscheck_laneA/` -> `verifier/` (`recheck.sh` is replaced by `verifier/run.sh`);
`CANDIDATE/logs/` -> `verifier/logs/`; `verify/independent/` -> `reimpl/`; `verify/R2-numerics/` ->
`R2-arb/` (its tampered JSON copies and the dense embedding `xA` are not shipped; `r2_tamper.py` and
`crosscheck_laneA/from_laneC.py` regenerate them). Lane B's checker, mentioned in R1 and R2, is not part of
this bundle and is not counted among the checkers.

The only edits to the reports are typographic (dash characters replaced by hyphens). In the copied logs a
private working path is replaced by `<work>`.

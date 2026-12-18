#!/bin/sh
# One-command check of the 59a certificate. Run from the bundle root:  sh verifier/run.sh
#   default : SHA-256 sums, the fast exact checker (about 10 s) and 17 red controls (about 3 min)
#   FULL=1  : also the float-free Sylvester/Bareiss checker (about 4 min) and lane A's checker (about 10 min)
# Needs python3 with numpy and python-flint (0.9.0 was used). Do not run with python -O.
set -e
cd "$(dirname "$0")/.."
CERT=certificate/k16_r302825278.json
echo "== SHA-256"
(cd certificate && sha256sum -c SHA256SUMS)
(cd verifier && sha256sum -c SHA256SUMS)
echo "== verify_sparse.py (exact integer Gram residual, Arb tail)"
python3 -I verifier/verify_sparse.py "$CERT"
echo "== red controls"
python3 -I verifier/controls.py "$CERT"
if [ "${FULL:-0}" = "1" ]; then
  echo "== judge_verify.py (Sylvester minors by fraction-free LU, no floating point)"
  python3 -I verifier/judge_verify.py "$CERT"
  echo "== lane A checker on the dense embedding"
  TMP=$(mktemp -d)
  python3 -I verifier/crosscheck_laneA/from_laneC.py "$CERT" "$TMP/k16"
  python3 -I verifier/crosscheck_laneA/check_cert.py "$TMP/k16"
  rm -rf "$TMP"
fi
echo "RESULT: PASS"

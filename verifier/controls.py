"""Red controls for verify_sparse.py.

Each control is a small change to the certificate that must be REJECTed; the unmodified
certificate must be ACCEPTed. The modified copies are written to a temporary directory.
usage: python3 -I verifier/controls.py certificate/k16_r302825278.json
"""
import copy, json, os, subprocess, sys, tempfile
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
CHECKER = os.path.join(HERE, 'verify_sparse.py')


def run(C, name, expect, tmp):
    p = os.path.join(tmp, name + '.json')
    with open(p, 'w') as fh:
        json.dump(C, fh)
    out = subprocess.run([sys.executable, '-I', CHECKER, p], capture_output=True, text=True)
    res = 'ACCEPT' if out.returncode == 0 else 'REJECT'
    lines = (out.stdout + out.stderr).strip().splitlines()
    last = lines[-1] if lines else ''
    ok = res == expect
    print(f"{'ok ' if ok else 'BAD'} {name:26s} -> {res}   [{last[:100]}]", flush=True)
    return ok


def main(src):
    C0 = json.load(open(src))
    r, B, sb = Fraction(C0['r']), Fraction(C0['B']), C0['sbits']
    cases = []

    def add(name, expect, f):
        C = copy.deepcopy(C0)
        f(C)
        cases.append((name, expect, C))

    add('unmodified', 'ACCEPT', lambda C: None)
    add('r_plus_2e-9', 'REJECT', lambda C: C.__setitem__('r', str(r + Fraction(2, 10**9))))
    add('r_upper_record', 'REJECT', lambda C: C.__setitem__('r', '3028252794909876/10000000000000000'))
    add('B_minus_1e-9', 'REJECT', lambda C: C.__setitem__('B', str(B - Fraction(1, 10**9))))
    add('B_plus_3e-9', 'REJECT', lambda C: C.__setitem__('B', str(B + Fraction(3, 10**9))))

    def neg_p(C):
        C['cube'][0]['P'][0][0] = -abs(C['cube'][0]['P'][0][0])
    add('P_negative_diag', 'REJECT', neg_p)

    def float_p(C):
        C['cube'][0]['P'][0][0] = C['cube'][0]['P'][0][0] + 0.5
    add('P_float_entry', 'REJECT', float_p)

    def zm_bump(C):
        C['cube'][5]['Z'][0][2] += 2 ** (sb - 2)
    add('Zm_entry_plus_quarter', 'REJECT', zm_bump)

    def zm_off(C):
        cb = C['cube'][3]
        cb['Z'].append([cb['m'], len(C['monomials']) - 1, 2 ** (sb - 4)])
    add('Zm_entry_off_support', 'REJECT', zm_off)

    def drop(C):
        del C['cube'][7]
    add('cube_block_dropped', 'REJECT', drop)

    def dup(C):
        C['cube'].append(copy.deepcopy(C['cube'][7]))
    add('cube_block_duplicated', 'REJECT', dup)

    def rd_neg(C):
        C['cube'][0]['Rd'][0] = -1
    add('Rd_index_negative', 'REJECT', rd_neg)

    def z0_asym(C):
        C['Z0'][3][4] += 2 ** (sb - 3)
    add('Z0_asymmetric', 'REJECT', z0_asym)

    def z0_bump(C):
        C['Z0'][3][4] += 2 ** (sb - 3)
        C['Z0'][4][3] += 2 ** (sb - 3)
    add('Z0_entry_plus_eighth', 'REJECT', z0_bump)

    def z0_border(C):
        C['Z0'][0][1] = 1
        C['Z0'][1][0] = 1
    add('Z0_border_nonzero', 'REJECT', z0_border)

    add('K_wrong', 'REJECT', lambda C: C.__setitem__('K', C['K'] - 1))

    def shrink(C):
        for cb in C['cube']:
            for M in (cb['P'], cb['Q']):
                for i in range(len(M)):
                    M[i][i] -= int(2 ** sb * 2e-9)
    add('cube_diag_minus_2e-9', 'REJECT', shrink)

    allok = True
    with tempfile.TemporaryDirectory() as tmp:
        for name, expect, C in cases:
            allok &= run(C, name, expect, tmp)
    print(f'ALL {len(cases)} CONTROLS AS EXPECTED' if allok else 'SOME CONTROL FAILED')
    return allok


if __name__ == '__main__':
    sys.exit(0 if main(sys.argv[1]) else 1)

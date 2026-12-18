import json, sys, copy
from fractions import Fraction as F
src = sys.argv[1]
C = json.load(open(src))
def dump(name, D):
    json.dump(D, open(f'tamper_{name}.json', 'w'))
D = copy.deepcopy(C); D['r'] = str(F(D['r']) + F(1, 10**9)); dump('r_up1e-9', D)
D = copy.deepcopy(C); D['r'] = str(F(D['r']) + F(2, 10**10)); dump('r_up2e-10', D)
D = copy.deepcopy(C); D['B'] = str(F(D['B']) - F(1, 10**9)); dump('B_down1e-9', D)
D = copy.deepcopy(C); D['B'] = str(F(D['B']) + F(3, 10**9)); dump('B_up3e-9', D)
# Z0 interior bump on a diagonal entry
D = copy.deepcopy(C); D['Z0'][5][5] += 2**52; dump('Z0_bump', D)
# Z0 border nonzero
D = copy.deepcopy(C); D['Z0'][3][0] = 1; D['Z0'][0][3] = 1; dump('Z0_border', D)
# P diagonal decreased on first block
D = copy.deepcopy(C); cb = D['cube'][0]; cb['P'][0][0] = -abs(cb['P'][0][0]); dump('P_neg', D)
# Z_m entry creating D support outside Rd x Cd: find an index pair not covered
D = copy.deepcopy(C)
N = len(D['monomials'])
for cb in D['cube']:
    Rs, Cs = set(cb['Rd']), set(cb['Cd'])
    # put entry at (a,a) with a not in Rd and not in Cd -> D_1 gets -v at (a,a)
    cand = [a for a in range(1, N) if a not in Rs and a not in Cs]
    if cand:
        a = cand[0]; cb['Z'].append([a, a, 2**40]); print('support tamper at m', cb['m'], 'a', a); break
dump('support', D)
# Z_m column-0 entry smuggled in the stored list
D = copy.deepcopy(C); D['cube'][0]['Z'].append([D['cube'][0]['m'], 0, 2**59]); dump('Zcol0', D)
# duplicated Z entry
D = copy.deepcopy(C); e = D['cube'][0]['Z'][0]; D['cube'][0]['Z'].append(list(e)); dump('Zdup', D)
# a float sneaked into P (should be rejected or at least not accepted with altered meaning)
D = copy.deepcopy(C); D['cube'][0]['P'][0][0] = float(D['cube'][0]['P'][0][0]) + 0.5; dump('Pfloat', D)

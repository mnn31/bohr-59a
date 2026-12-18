# Informational sanity check (not part of the proof): for the page's explicit family
# H = 1 + 2 h_theta (Re H > 0), the degree<=16 weighted l1 sum at r0 must be <= B (by (5.1)).
import mpmath as mp
from fractions import Fraction
mp.mp.dps = 50
th = mp.mpf('0.683834403630715095388')
r0 = mp.mpf(151412639) / 500000000
B = mp.mpf(576460740430463617) / 2**59
D = 80
# h = Nm / Den, Den = 1 - c(z+w) + zw ; solve Den*h = Nm coefficientwise
c = mp.cos(th); a = mp.exp(1j * th) / 2
h = {}
def get(j, k): return h.get((j, k), 0) if j >= 0 and k >= 0 else 0
for n in range(1, D + 1):
    for j in range(n + 1):
        k = n - j
        num = (a if (j, k) in ((1, 0), (0, 1)) else 0) - (1 if (j, k) == (1, 1) else 0)
        h[(j, k)] = num + c * (get(j - 1, k) + get(j, k - 1)) - get(j - 1, k - 1)
def W(Kmax, r): return 2 * sum(abs(v) * r ** (j + k) for (j, k), v in h.items() if j + k <= Kmax)
print("W16(r0) =", mp.nstr(W(16, r0), 20), " B =", mp.nstr(B, 20), " B - W16 =", mp.nstr(B - W(16, r0), 6))
print("W80(r0) =", mp.nstr(W(80, r0), 20), "(<1 expected since r0 < rho*)")
rho = mp.mpf('0.302825279490987594821834194063')
print("W80(rho*+1e-12) =", mp.nstr(W(80, rho + mp.mpf('1e-12')), 20))

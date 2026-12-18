from fractions import Fraction as F
from math import isqrt
r, s = F("0.302825278"), F("0.302825278457")
assert r == F(151412639,500000000)
B = F(576460740430463617, 2**59)
def cap(n):  # rational >= 2 sqrt(n)
    c = F(isqrt(4*n*10**12) + 1, 10**6); assert c*c >= 4*n; return c
u = B*s/r + sum(cap(n)*(s**n - s*r**(n-1)) for n in range(2, 17))
u += sum(cap(n)*s**n for n in range(17, 31))
# tail n>=31: 2sqrt(n) <= n+1; sum_{n>=N}(n+1)s^n = s^N((N+1)-N s)/(1-s)^2
N=31; u += s**N*((N+1)-N*s)/(1-s)**2
assert all(2*n**0.5 <= n+1 for n in range(31,10**4))
print("slack", float(1-u))
# push: largest s with 12 decimals
lo,hi=s,F("0.3028252795")
def ok(s):
    u = B*s/r + sum(cap(n)*(s**n - s*r**(n-1)) for n in range(2, 17)) + sum(cap(n)*s**n for n in range(17, 31)) + s**N*((N+1)-N*s)/(1-s)**2
    return u<1
print(ok(F("0.302825278457")), ok(F("0.302825278458")), ok(F("0.302825278459")))

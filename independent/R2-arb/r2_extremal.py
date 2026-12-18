# Sanity: degree-16 partial Bohr sums of explicit Herglotz functions at r0 must be <= B.
import mpmath as mp
mp.mp.dps = 40
K=16
r0 = mp.mpf(151412639)/500000000
B = mp.mpf(576460740430463617)/mp.mpf(2)**59
def coeffs_htheta(th, Kmax):
    # h = Num/Den, Num = e^{i th}/2 (z+w) - zw, Den = 1 - cos th (z+w) + zw ; solve Den*h = Num
    e = mp.expj(th)/2; c = mp.cos(th)
    h = {}
    for n in range(Kmax+1):
        for a in range(n+1):
            b = n-a
            num = 0
            if (a,b) in ((1,0),(0,1)): num = e
            if (a,b) == (1,1): num = -1
            v = num + c*(h.get((a-1,b),0) + h.get((a,b-1),0)) - h.get((a-1,b-1),0)
            h[(a,b)] = v
    return h
def partial(th, r, Kmax=K):
    h = coeffs_htheta(th, Kmax)
    return sum(2*abs(v)*r**(a+b) for (a,b),v in h.items() if a+b>=1)
th_star = mp.mpf('0.683834403630715095388')
S16 = partial(th_star, r0)
print('theta*: S16 =', mp.nstr(S16,20), ' B - S16 =', mp.nstr(B-S16,6))
Sfull = partial(th_star, r0, 200)
print('theta*: S_200 =', mp.nstr(Sfull,20), ' 1 - S200 =', mp.nstr(1-Sfull,6), ' tail17..200=', mp.nstr(Sfull-S16,6))
# maximize S16 over theta
f = lambda t: -partial(t, r0)
best = mp.findroot(lambda t: mp.diff(lambda u: partial(u,r0), t), th_star)
print('argmax_theta S16 =', mp.nstr(best,15), ' S16 =', mp.nstr(partial(best,r0),20), ' B - max =', mp.nstr(B-partial(best,r0),6))
# Newman tail actually needed vs the bound used
T = 2*mp.nsum(lambda n: mp.sqrt(n)*r0**n, [17, mp.inf])
print('Newman tail T =', mp.nstr(T,15), ' 1-B-T =', mp.nstr(1-B-T,10))

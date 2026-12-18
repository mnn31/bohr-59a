# unit tests of the interval LDL^T PD test against exact rational LDL^T (Fractions)
import random, sys
from fractions import Fraction
sys.path.insert(0, '.')
from indep_check import interval_pd
import gmpy2
from gmpy2 import mpfr

def exact_pd(A):
    n=len(A); M=[[Fraction(x) for x in row] for row in A]
    for p in range(n):
        if M[p][p] <= 0: return False
        for j in range(p+1,n):
            t=M[j][p]/M[p][p]
            for k in range(p+1,n): M[j][k]-=t*M[p][k]
    return True

# rounding-mode sanity
c=gmpy2.get_context().copy(); c.precision=53; c.round=gmpy2.RoundUp
with gmpy2.context(c):
    a=mpfr(1)/3
c.round=gmpy2.RoundDown
with gmpy2.context(c):
    b=mpfr(1)/3
assert a>b, "directed rounding not active"
random.seed(1)
agree=0; pdcount=0
for trial in range(300):
    n=random.randint(1,9)
    X=[[random.randint(-2**40,2**40) for _ in range(n)] for _ in range(n)]
    A=[[sum(X[i][k]*X[j][k] for k in range(n)) for j in range(n)] for i in range(n)]
    shift=random.choice([0,1,-1,10**6,-10**6, -2**20])
    for i in range(n): A[i][i]+=shift
    if random.random()<0.3:  # rank-deficient singular
        for i in range(n): A[i][-1]=A[-1][i]=0
    ex=exact_pd(A); iv,_=interval_pd(A,128)
    assert not (iv and not ex), ("FALSE ACCEPT", A)
    agree+= (iv==ex); pdcount+=ex
print("trials 300, exact PD:",pdcount,"interval agrees:",agree)
# near-singular PD: Hilbert-like integer matrix scaled
n=12
from math import lcm
L=1
for i in range(2*n): L=lcm(L,i+1)
H=[[L//(i+j+1) for j in range(n)] for i in range(n)]
print("hilbert12 exact",exact_pd(H),"iv128",interval_pd(H,128)[0],"iv256",interval_pd(H,256)[0])
H[n-1][n-1]-= 1  # tiny perturbation
print("perturbed exact",exact_pd(H),"iv256",interval_pd(H,256)[0])

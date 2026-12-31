"""Exact Gibbs weights and finite logarithm identities. Standard Python only."""
from fractions import Fraction as F
from math import comb,prod
from itertools import product

def test(p):
    def beta(a,b):
        return sum(pow(a,k,p)*pow(a+b,p-k,p)*pow(k,-1,p)
                   for k in range(1,p))%p
    for k in range(1,p):
        assert comb(p,k)%p==0
        assert (comb(p,k)//p-(-1)**(k-1)*pow(k,-1,p))%p==0
    for a,b in product(range(p),repeat=2):
        assert beta(a,b)==(((a+b)**p-a**p-b**p)//p)%p
        assert beta(a,b)==beta(b,a)
    for a,b,c in product(range(p),repeat=3):
        assert (beta(a,b)+beta(a+b,c)-beta(b,c)-beta(a,b+c))%p==0
    for n in range(1,7):
        factors=[]
        for j in range(1,n+1):
            m=p**j-1
            t=F(1,m+1)
            # Exponentiating the objective with the Gibbs weights gives m+1.
            assert F(1,t)==F(m,1-t)==m+1
            factors.append(F(m+1,m))
            assert beta(1,m)==0
        assert prod(factors)==F(p**(n*n),prod(p**n-p**i for i in range(n)))
    print(f'p={p}: all {p**3} cocycle triples and GL orders through n=6 passed. '
          f'Carry(1,p-1)={beta(1,p-1)}, exp(gap)={F(p,p-1)}.')
for p in (3,5,7,11,13,17,19):test(p)

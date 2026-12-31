#!/usr/bin/env python3
"""Finite controls for the comparison. Standard Python 3.9+, no imports of external projects.
This tests arithmetic examples. It does not run Lean or prove infinite assertions.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import comb, isqrt, prod

def check_information():
    # Encode a 2-by-2 binary matrix as four bits. Addition is XOR.
    G = {x for x in range(16) if ((x >> 3 & x) ^ ((x >> 2) & (x >> 1))) & 1}
    assert len(G) == 6
    law = [(a,b,c) for a,b,c in product(range(16), repeat=3) if a^b^c in G]
    assert len(law)==1536
    for i,j in ((0,1),(1,2),(0,2)):
        table=Counter((r[i],r[j]) for r in law)
        assert len(table)==256 and set(table.values())=={6}
    # For every fixed b, conditional joint density relative to product marginals.
    for b in range(16):
        pairs=[(a,c) for a,k,c in law if k==b]
        rows=Counter(a for a,c in pairs)
        cols=Counter(c for a,c in pairs)
        assert {Q(v*len(pairs),rows[a]*cols[c]) for (a,c),v in Counter(pairs).items()}=={Q(8,3)}
    # exp of the four-entropy expression because these variables are uniform on support.
    assert Q(256**2,16*len(law))==Q(8,3)==1/prod(1-Q(1,2**j) for j in (1,2))
    # Equal marginal entropy, yet MI is zero for independent fair bits.
    assert Q(2*2,4)==1 and min(2,2)==2
    print('GL_2(F_2): 1536 accepted triples. All pairs uniform, exp(I_cond in nats) = 8/3.')

def check_frobenius():
    A=[3*t%5 for t in range(5)]
    B=[(4*t+3)%5 for t in range(5)]
    B0=[4*t%5 for t in range(5)]
    assert all((B[t]+1)%5==B0[(t+1)%5] for t in range(5))
    traces=[sum(A[A[P[t]]]==t for t in range(5)) for P in (B,B0)]
    assert traces==[0,5]
    # F4 = F2[u]/(u^2+u+1). Encode a+bu by a+2b.
    def mul(x,y):
        a,b=x%2,x//2
        c,d=y%2,y//2
        return ((a*c+b*d)%2)+2*((a*d+b*c+b*d)%2)
    lines=[(1,y) for y in range(4)]+[(0,1)]
    def image_rank(t,s):
        return int(mul(t[0],s[0])!=mul(t[1],s[1]))
    def twist(t):
        return tuple(mul(x,x) for x in t)
    for s in lines:
        equal=all([image_rank(t,s)==image_rank(twist(t),s) for t in product(range(4),repeat=2)])
        assert equal==(s==twist(s))
    s,t=(1,2),(2,1)
    assert (image_rank(t,s),image_rank(twist(t),s))==(0,1)
    print('Conjugate permutations, different mixed traces (0,5). F4: all 5 lines, 16 row tests each, witness (0,1).')

def digits(x,p,n):
    # x in Z/p^n. Lift residues by Frobenius iteration to Teichmueller representatives.
    x%=p**n
    out=[]
    for i in range(n):
        a=x%p
        out.append(a)
        x=(x-pow(a,p**(n-i-1),p**(n-i)))//p
    return tuple(out)

def check_witt():
    for p in (2,3,5,7):
        delta=lambda z: ((z-z**p)//p)%p
        blocks=[digits(z,p,3) for z in range(p**3)]
        assert len(set(blocks))==p**3
        for j in range(1,4):
            assert set(Counter(t[:j] for t in blocks).values())=={p**(3-j)}
        assert all(t[:2]==(z%p,delta(z)) for z,t in enumerate(blocks))
        for a,b in product(range(p**2),repeat=2):
            assert delta(a+b)==(delta(a)+delta(b)-((a+b)**p-a**p-b**p)//p)%p
            assert delta(a*b)==(a**p*delta(b)+b**p*delta(a))%p
    assert digits(2,5,2)==(2,4) and digits(1,5,2)==(1,0)
    print('Witt: depth-three bijections, uniform prefixes and depth-two carry/product checks at 2,3,5,7.')
    # Small, independently lifted CM examples. No use of the stated refinement in computing the unit root.
    count=0
    for p in (5,13,17,29,37,41):
        a=next(a for a in range(-isqrt(p),isqrt(p)+1) if a%4==1 and isqrt(p-a*a)**2==p-a*a)
        prev=Q(1)
        for r in (1,2,3):
            q=p**r
            m=(q-1)//4
            mod=q**3
            L=Q(comb(2*m,m),(-4)**m)
            R=L/prev
            prev=L
            alpha=2*a%p
            for _ in range(3*r):
                alpha=(2*a-p*pow(alpha,-1,mod))%mod
            assert (alpha**2-2*a*alpha+p)%mod==0
            res=R.numerator*pow(R.denominator,-1,mod)%mod
            z=res*pow(alpha,-1,mod)%mod
            v=sum(pow(j*j,-1,q) for j in range(1,m+1) if j%p)*pow(16,-1,q)%q
            assert z==(1+q*q*v)%mod
            assert digits(z,p,3*r)==(1,)+(0,)*(2*r-1)+digits(v,p,r)
            if (p,r)==(5,1):
                assert (alpha,res,z)==(12,62,26) and digits(z,5,3)==(1,0,1)
            count+=1
    print(f'CM digit identity: {count} cases. At p=5, r=1: alpha=12, R=62, R/alpha=26 mod 125, digits (1,0,1).')

def check_lag():
    # u=(2+i)^4 / 25; Q(T)=(1-uT)(1-conj(u)T)
    a,b=1,0
    for _ in range(4):
        a,b=2*a-b,a+2*b
    assert (a,b)==(-7,24)
    real=Q(a,25)
    assert real/2==Q(-7,50) and 2*real==4*Q(-7,50)
    # Multiset (1,1) under eigenvalue squaring versus pairwise products.
    vals=[1,1]
    assert sum(z*z for z in vals)==2 and sum(x*y for x,y in product(vals,repeat=2))==4
    print('Single norm-5 split hit: C1=-7/50, g1=-14/25. Shift versus eñe square first ghosts: 2,4.')

if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Please run without -O.')
    check_information()
    check_frobenius()
    check_witt()
    check_lag()

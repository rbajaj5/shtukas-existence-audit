"""Exact checks of the D-term construction in Flat.md, with the common scale removed."""
from collections import Counter
from itertools import product
from math import prod

def build(N):
    k=N//2
    m=2**k
    q=m*m
    odd=N%2
    D=2**N
    total=Counter()
    for j in range(q):
        for expand in range(1+odd):
            # expand==1 doubles the a,b bonds to produce delta_01 delta_23.
            # expand==0 on odd N doubles the c,d bonds for epsilon_03 epsilon_21.
            p=k+expand
            left,right=2**p,2**(N-p)
            def table(i,x,u,v):
                z,y=divmod(x,q)
                core=[y==(u%m)*m+v%m, y==j and u%m==v%m,
                      y==(v%m)*m+u%m, y==j and u%m==v%m][i]
                if not core or not odd: return int(core)
                if expand: return int(z==u//m)
                return int(z==v//m) if i in (0,2) else z-v//m
            # Generate the full four lookup tables, then contract their nonzero entries.
            T={}
            for i,u,v in product(range(4),range(left),range(right)):
                col=[(x,table(i,x,u,v)) for x in range(D)]
                assert all(s in (-1,0,1) for _,s in col)
                T[i,u,v]=[(x,s) for x,s in col if s]
            for a,b,c,d in product(range(left),range(left),range(right),range(right)):
                for cells in product(T[0,a,c],T[1,a,d],T[2,b,d],T[3,b,c]):
                    xs,signs=zip(*cells)
                    total[xs]+=prod(signs)
    assert q*(1+odd)==D
    # Equality on the support, and absence of any extra nonzero entry.
    assert {x:v for x,v in total.items() if v}=={(a,b,a,b):1 for a,b in product(range(D),repeat=2)}
    print(f'N={N}, D={D}: checked {D} terms over {D**4} inputs, {D*D} nonzero values, all correct.')
for N in range(7):build(N)

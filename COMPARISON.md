# What the two public projects can test

Comparison with the [15 December paper](https://www.ulam.ai/archive/shtukas-over-spec-z.pdf). The examples below check interpretations. No example here establishes a step of the existence argument. The source links pin the public revisions inspected. Run `python3 compare.py` for an independent finite check using the Python standard library. The expected output is in `compare.txt`.

## Entropy on a chain and conditional information

In §§3–4, the pairing on a fixed finite support is $\int x^*(u)y^*(u)\,du$, with entropy measured in nats. Thus for nested indicators it gives the entropy of the coarser variable. On such a chain (O2) prescribes the same covariance for the Gaussian filtrations. Two **independent fair bits** show why the restriction matters. The indicator quantiles on a common support both equal $1_{(0,\ln 2]}$, giving $\ln 2$, whereas mutual information is zero. The two partitions are incomparable. This does not contradict (O2).

For a finite variable $Z$ write $N(Z)=\lVert F([Z])\rVert^2=H(Z)$ as in Theorem 4.2, assuming an object and realizing the finite law on uniform coordinates. In [Langlands-Local-Information, PROOF.md](https://github.com/rbajaj5/Langlands-Local-Information/blob/464cf64effe02ad1b0678f360b9f2e0445542d01/PROOF.md#L3-L42), take three uniform independent matrices over $\mathbb F_p$, then condition on their sum being invertible. Each ordered pair has exactly $|\mathrm{GL}_n|$ completions, so all pairs are independent. Fixing the middle and left matrices leaves that many choices of the right. Consequently

$$
N(A,B)+N(B,C)-N(B)-N(A,B,C)
=(\ln 2)I_{\rm bits}(A;C\mid B)
=-\ln\prod_{j=1}^n(1-p^{-j})=\ln L_p(1,V_n).
$$

The last step uses the specified unramified direct sum and its local determinant. This expression uses four squared norms. The script checks all 1,536 accepted triples for $p=n=2$, where the answer is $\ln(8/3)$. In [Gram LOCAL.md](https://github.com/rbajaj5/a183068-supercongruence/blob/a59fc418cbdad72211d2d15a5655397be96afbe0/experiments/gaussian-prime-gram-zooms/LOCAL.md#L68-L83), a related identity $(\ln 2)I_{\rm bits}=\lambda K'(\lambda)-K(\lambda)$ follows by integrating the log density under a deliberately tilted Haar law. That experiment measures dependence created by the tilt.

## An exact one-row identity for the local factor

Here is another way to recover the same number, using the actual objective of (A5). Write $m_j=p^j-1$ and let $B_m(t)$ denote the right-hand objective on a single row $[1\mid m]$ at weights $(t,1-t)$, where $m\ge1$. In M64137 lines 138–148 and M32461 lines 44–51 the constraints force $t=\dim U$. For any such dimension the single nonzero data column fills the ambient line. A nondegenerate Gaussian indicator filtration supplies every $t\in(0,1)$ by varying its step, conditional on the object (Theorem 4.2). The zero subspace gives $t=0$. The scalar computation is independent of existence.

$$
B_m(t)=h(t)+(1-t)\ln m
=\ln(m+1)-D_{\rm KL}\big((t,1-t)\,\Vert\,(1,m)/(m+1)\big).
$$

The positive part in (A5) changes nothing here. Taking the difference of **right sides** at the maximizing dimension and at zero gives

$$
\sum_{j=1}^n \left[B_{m_j}(p^{-j})-B_{m_j}(0)\right]
=\sum_{j=1}^n\ln\frac{p^j}{p^j-1}
=\ln L_p(1,V_n).
$$

For $p=n=2$ the two ratios are $2$ and $4/3$. This uses the particular representation in the local repository. The identity neither identifies the local indices on the left of (A5) with information nor allows subtraction of two inequalities to infer an index bound. Holding the column sums fixed also prevents replacing the objective by its free Gibbs maximum in general. For $m=1,t=0$ the constrained value is zero and the free maximum is $\ln2$.

### A Witt carry can vanish at exactly those inputs

For odd $p$ the homogeneous finite logarithm of Proposition 17.2 satisfies

$$
\beta_p(a,b)=\sum_{k=1}^{p-1}\frac{a^k(a+b)^{p-k}}k
=\frac{(a+b)^p-a^p-b^p}{p}\pmod p.
$$

The numerator is divided in the integers first. Indeed, expand $b^p=((a+b)-a)^p$ and use $\binom pk/p\equiv(-1)^{k-1}/k$. This gives
$c_1(a+b)-c_1(a)-c_1(b)=-\beta_p(a,b)$. The cocycle law follows by cancellation on three inputs. The real additive defect uses $(a+b)h(a/(a+b))$ and satisfies the same cocycle law.

For **the same row** $(1,p^j-1)$ every monomial in the finite logarithm vanishes, since $1+(p^j-1)=0\bmod p$. The real entropy defect is positive, and so is the local log ratio above. For example $p=3,j=1$ gives a zero carry and $\ln(3/2)$ as the information increment. The rational optimizing weight $p^{-j}$ has no reduction modulo $p$. Thus a shared cocycle law does not give equality of these quantities.

[Exact controls](carry.py) check the polynomial coefficient congruence, all residue pairs and triples for seven odd primes and the rational factor obtained by exponentiating the difference of objectives against the order formula for $\mathrm{GL}_n$, $n\le6$. See [output](carry.txt).

## Frobenius and what a local polynomial forgets

[Definition 5.3, p. 14](https://www.ulam.ai/archive/shtukas-over-spec-z.pdf#page=14) tests $\dim t^{(p)} \operatorname{red}_p S=\dim t\operatorname{red}_p S$ for **every** matrix over $\overline{\mathbb F}_p$. Matrices over $\mathbb F_p$ alone give a tautology. In the ordinary perfect-field case, coordinate Frobenius $\phi$ identifies the left side with $\dim t\phi^{-1} S$ for the reduced subspace $S$. Taking $\ker t=S$ forces $\phi^{-1}S=S$ by equal dimensions. Uniqueness of reduced row echelon form then gives a basis over $\mathbb F_p$. The converse follows by applying $\phi$. This proof uses ordinary vector spaces.

Let $K=\mathbb F_4$ and $\theta^2+\theta=1$. For $S=K(1,\theta)$ and $t=(\theta,1)$ the two image dimensions before and after twisting are 0 and 1, as in Example 5.5. The script checks all five lines and all 16 row matrices. The [separate Frobenius classes](https://github.com/rbajaj5/Langlands-Local-Information/blob/464cf64effe02ad1b0678f360b9f2e0445542d01/FROBENIUS.md#L13-L24) in the local project answer a different question. Modulo 5 take $A(t)=t/2$, $B(t)=(3t+1)/2$, $B_0(t)=3t/2$. Conjugating $B$ by translation by 1 gives $B_0$. They have the same Euler polynomial, but $A^2B$ is a nonidentity translation and $A^2B_0$ is the identity, with permutation traces 0 and 5. Individual polynomials lose the relative placement of the two actions.

## A direct comparison of Witt digits

In §10 the expansion is $z=\sum_j p^j[c_j(z)]$ over $\mathbb Z_p$, with Teichmüller lifts. Thus $c_1(z)=(z-z^p)/p\bmod p$. At $p=5$, $c_1(1+1)=4$ while $2c_1(1)=0$. For $E$ uniform modulo $p^n$, the prefix through digit $j$ is uniform on $p^{j+1}$ values. Two prefixes of the same variable are nested, so their entropy pairing is $(1+\min(i,j))\ln p$. Multiplying by $\kappa/\ln p$ gives the single-variable kernel in Definition 10.1(b). This calculation supplies neither the other axioms nor a Gaussian digit calculus.

The [Gaussian unit-root refinement](https://github.com/rbajaj5/a183068-supercongruence/blob/a59fc418cbdad72211d2d15a5655397be96afbe0/experiments/gaussian-prime-gram-zooms/CM_REFINEMENT.md#L3-L20) gives a more direct test than an analogy with a product of series. Let $p\equiv1\bmod4$, $m=(p^r-1)/4$ and $v=\sum_{1\le j\le m,\ p\nmid j} j^{-2}/16$. For the normalized Legendre ratio $R_r$ and unit root $\alpha$ there, the claimed refinement $R_r/\alpha\equiv1+p^{2r}v\pmod{p^{3r}}$ is equivalent by uniqueness of the digits to

$$
(c_0,\ldots,c_{3r-1})(R_r/\alpha)=(1,\underbrace{0,\ldots,0}_{2r-1},c_0(v),\ldots,c_{r-1}(v)).
$$

At $p=5,r=1$ the unit root of $X^2-2X+5$ is $12\bmod125$, and $R_1=-1/2\equiv62$. The quotient is 26 with digits $(1,0,1)$. The script lifts the root independently and checks 18 cases, $p=5,13,17,29,37,41$ and $r=1,2,3$. The general congruence remains an input to the translation.

## Where a ghost identity does apply

In [LAGS.md](https://github.com/rbajaj5/a183068-supercongruence/blob/a59fc418cbdad72211d2d15a5655397be96afbe0/experiments/gaussian-prime-gram-zooms/LAGS.md#L9-L42), let $L$ be the second tensor action on the eigenvalue-1 space of $M_s\otimes M_t$ and $Q=\det(I-TL)$. Taking the Cesàro average of each unit phase projects onto that space. In the determinant sign convention, for $d>0$,

$$
[T^d]\bigl(-TQ'/Q\bigr)=\operatorname{tr}(L^d)=4C_d,\qquad \deg Q=4C_0.
$$

With one split hit of norm 5 in each row and no other counts, $(2+i)^4/25=(-7+24i)/25$ gives $C_1=-7/50$. A root order cannot give this signed lag. Moreover [ENE.md](https://github.com/rbajaj5/a183068-supercongruence/blob/a59fc418cbdad72211d2d15a5655397be96afbe0/experiments/gaussian-prime-gram-zooms/ENE.md#L47-L61) distinguishes an index shift $g_j(F_dA)=g_{dj}(A)$ from pointwise multiplication of ghosts. With $A=(1-T)^2$ the first ghost of $F_2A$ is 2, that of $A\star A$ is 4. Even ghost injectivity needs care after reduction, since $1-T^p$ and $1$ have identical logarithmic derivatives over $\mathbb F_p$. None of these formal-series operations implies the all-matrix descent condition.

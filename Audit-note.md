# Shtukas over Spec ℤ · audit of existence

[Public audit and graph](https://github.com/rbajaj5/shtukas-existence-audit) · [ULAM, Theorem 8.7](https://www.ulam.ai/archive/shtukas-over-spec-z.pdf#page=23) · [Theorem 5.6](https://www.ulam.ai/archive/shtukas-over-spec-z.pdf#page=15) · [MIT original release](https://math.mit.edu/~drew/alpoge-anon-claude/release/project-13/)

## Verdict

**Lean 4.34.1 accepted the numerical existence proof.** I checked all 14 original archive hashes and rebuilt the 1,707 project modules imported by the three existence roots. The [original proof and expanded composition](https://github.com/rbajaj5/shtukas-existence-audit/blob/main/audit.log) both use only `propext`, `Classical.choice` and `Quot.sound`. A separate Nanoda replay accepted 98,373 declarations from the MIT export, including the isolated proof under an audit name. The rebuild covers existence. MIT's full-project run remains external evidence.

## What the theorem says

Put $D=2^N$ and $I(x)=1[x_0=x_2,\ x_1=x_3]$. For each term choose $p\in\{0,\ldots,N\}$, $h\in\mathbb N$ and four tables with entries in $\{-1,0,1\}$. Its value is

$$
B(x)=2^{-h}\sum_{a,b<2^p}\sum_{c,d<2^{N-p}}
 A_0(x_0,a,c)A_1(x_1,a,d)A_2(x_2,b,d)A_3(x_3,b,c).
$$

The [source](https://github.com/rbajaj5/shtukas-existence-audit/blob/main/Source.md) defines `w746401` as the existence of $J$ such terms and an integer function $Z$ with $|\theta I(x)-\sum_j B_j(x)-Z(x)|\le\varepsilon$ everywhere. In `w026558` there are $\delta>0$ and natural $C$ such that for arbitrarily large $N$, **every** $J\le 2^{\delta N}$ fails at $\theta=2^{-CN}$ and $\varepsilon=2^{-2CN}$. The first dyadic number scales the signal. The proof `w423685` derives two consequences of failure and invokes their incompatibility.

## Which steps depend on which

* Strict four-point separation leads to a comparison flat (`w873584`). `Flat.v951689` gives a pointwise homogeneous minorant preserving comparison in one direction. The two implications called `w549186` start from comparison and from the lower bound respectively. An [extra Lean check](https://github.com/rbajaj5/shtukas-existence-audit/blob/main/FlatCheck.lean) retains the precise family in which the flat is minimal.
* The [proof graph](https://github.com/rbajaj5/shtukas-existence-audit/blob/main/Export.md) places the support integral in the height construction. Both height branches use the nonempty identity. M03774 and M11587 give separate extensions to all finite label sets. Neither the integral definition nor those identities are dependencies of the comparison or Liouville implications.
* `v452872` supplies a binary model with a common family of local heights. `w811547` promotes a model to an arithmetic object. `w487609` concludes by replacing its reductions. Frobenius preserves the **dimensions** of all matrix images over the algebraic closure for the replacement. The proof does not establish that the replacement differs from the original. The conclusion is numerical. A geometric realization and uniqueness remain separate questions.

## Independent checks and limits

An [explicit construction](https://github.com/rbajaj5/shtukas-existence-audit/blob/main/Flat.md) gives $J=D$ at every size, hence $\delta<1$. At $C=0$ even zero terms suffice. For $C,N\ge3$ and a common split, packing column sums gives $J\ge D/((C+5)N+3)$. A Hamming-distance refinement gives $J\ge D/(128((C+5)N+2))$ for a common split even at $C=1,2$ and $N\ge4$. Two opposite extreme splits defeat that particular rank argument. The full mixed-split theorem, realization of the height models, compactness and base change rely on the released formal results. An independent mathematical proof of those constructions is outside the checks completed here.

The [comparison](https://github.com/rbajaj5/shtukas-existence-audit/blob/main/COMPARISON.md) gives an exact (A5) identity. For the row $[1\mid p^j-1]$ the entropy objective increases by $\ln(p^j/(p^j-1))$ between dimensions zero and $p^{-j}$. Summing recovers the local information factor. The corresponding finite Witt carry vanishes at odd primes. Two independent fair bits have indicator quantile pairing $\ln 2$ and zero mutual information. Over $\mathbb F_4$ a line can have image dimensions 0 and 1 before and after twisting. The Gaussian-prime unit-root refinement translates into a block of Teichmüller digits, tested in 18 cases.

No conclusion about ABC, GRH or Artin holomorphy is drawn. The repository provides [build commands](https://github.com/rbajaj5/shtukas-existence-audit/blob/main/Source.md), the [current verification record](https://github.com/rbajaj5/shtukas-existence-audit/blob/main/STATUS.md) and the [isolated replay](https://github.com/rbajaj5/shtukas-existence-audit/blob/main/existence.log).

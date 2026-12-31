# From the four-cycle bound to a Liouville flat

Source audit of [ULAM, §§8.1–8.7](https://www.ulam.ai/archive/shtukas-over-spec-z.pdf#page=20). Locations below refer to `Arithmetic/project-13/src/P/Mxxxxx.lean` in the [archived release](https://github.com/AndrewVSutherland/alpoge-anon-claude/tree/d4095ece07abc1a29b3b774a14932f72dc158b13/original). The default namespace is `w357961`. This appendix traces the source and independently checks selected mathematical steps. Kernel results must be read from the separate build record.

## What the lower bound says

Write $[m]=\{0,\dots,m-1\}$, $D=2^N$, and $I(x)=\mathbf 1[x_0=x_2,\ x_1=x_3]$ on $[D]^4$. In M32970 lines 11–30, each summand independently chooses $0\le p\le N$, $h\in\mathbb N$ and four tables with entries in $\{-1,0,1\}$. Its value is

$$
B(x)=2^{-h}\!\sum_{a,b<2^p}\sum_{c,d<2^{N-p}}
 A_0(x_0,a,c)A_1(x_1,a,d)A_2(x_2,b,d)A_3(x_3,b,c).
$$

The predicate `w746401 N J θ acc` asks for $J$ such terms and one integer-valued function $Z$ with $|\theta I(x)-\sum_j B_j(x)-Z(x)|\le\mathrm{acc}$ at every input. The proposition `w026558` asserts that some real $\delta>0$ and natural $C$ work for arbitrarily large $N$ so that **every** natural $J\le 2^{\delta N}$ fails this test at $\theta=2^{-CN}$ and $\mathrm{acc}=2^{-2CN}$. The first number scales the signal. ULAM p. 23 calls both numbers accuracies. There is no explicit exponent or eventual lower bound in this statement.

### An exact construction with $J=2^N$ and a strict constraint on the exponent

**Independent argument.** Suppress the common factor $2^{-CN}$ by setting $h=CN$ in every term and take $Z=0$. First suppose $N=2k$. Let $m=2^k$, put $p=k$, and identify the input alphabet with $[m]^2$. For each $j\in[m]^2$ choose the tables

$$
[x_0=(a,c)],\quad [x_1=j][a=d],\quad [x_2=(d,b)],\quad [x_3=j][b=c].
$$

Every input satisfying opposite-pair equality has exactly one contributing $j,a,b,c,d$. Other inputs give zero.

For $N=2k+1$, write each $x_i$ as its $2k$-bit part and one bit $z_i$. Apply the preceding construction to the first part. For the last bit put $\varepsilon(u,v)=v-u$ and write $\delta_{ij}=[z_i=z_j]$. The two-by-two determinant gives

$$
\delta_{02}\delta_{13}=\delta_{01}\delta_{23}
  +\varepsilon(z_0,z_3)\varepsilon(z_2,z_1).
$$

Each old term therefore gives two legal terms on the larger alphabet.

* For the first, double the $a,b$ bonds ($p=k+1$). At each end of these bonds multiply by the indicator that the new bond bit equals the local input bit.
* For the second, double the $c,d$ bonds ($p=k$). At vertices $0,2$ copy the input bit onto the respective bond via an indicator. At vertices $3,1$ multiply by the input bit minus that bond bit. Summing the extra bits produces precisely the two signed factors above.

All table entries remain signs or zero. The total number of terms is $2\cdot 2^{2k}=D$ for odd $N$, and $D$ for even $N$. Thus **every** witness of the formal lower bound has $0<\delta<1$ because $\delta\ge1$ includes this legal $J$ at every size. Also $C\ge1$ because $C=0$ allows $J=0$ and $Z=I$. The [table verifier](tables.py) constructs all four tables, contracts their nonzero entries with exact signs and compares the full support and values at $0\le N\le6$. See [output](tables.txt). Lean 4.34.1 also [checked the signed last-bit contraction](LastBit.lean) on Booleans with [no axiom dependencies](bit.log). The extension to all $N$ is on paper.

A single legal term at $p=h=0$ can already give $[x_0=x_3][x_1=x_2]$ by copying the two bond indices. Its $01\mid23$ matrix is a permutation of rank $D^2$. This rules out reading a summand as rank one across that cut.

## Where the contradiction occurs

[Lean output](bound.log) confirms that the proof at M91195 lines 10–11 is exactly

```lean
theorem w423685 : w026558 :=
  Classical.byContradiction fun h => v211985 (v816579.w091369 h) (v816579.w761452 h)
```

* M37296 lines 26–67 use failure of the bound to exclude a comparison flat with thresholds bounded above by a constant times $C^3$ (`w630478`, M84683 line 72). The implication `w219943.w284285` then rules out the corresponding strict four-point separation. This direction needs no prior flat existence.
* M84683 line 94 and M12252 line 98 convert that failure into two simultaneous approximation statements. M95262 lines 13–39 define them. The first (`w499401`) concerns four-cycle approximations with bounded dyadic exponents, residuals and integer carries. The second (`w159696`) concerns routing every permutation of a binary vector space through edges from a spanning family, with quantitative bounds.
* M22157 lines 19–48 (`v211985`) combine those statements. The final call `w400053` uses `v205952` (M89301 line 65) and `v523691` (M31428 line 19). M04558 lines 148–151 combine two low-rank errors via `w341364` and finish with `w415100` (M76981 lines 103–149). The large intervening constructions are imported proof obligations for this review.

### The two statements used against failure

The distinction between these two uses of comparison prevents an apparent circle. In M37296, failure of the desired estimate first excludes a flat for a **restricted** threshold class. M16933 is a general implication for any threshold class. Its contrapositive excludes strict separation for the restricted class. M84683 and M12252 then give the two statements below. Only **after** the contradiction is proved does the proof obtain separation and a flat for unrestricted thresholds.

Here is a transcription of M95262 lines 13–39. For a target $f$ and a specified network family, write $R(f;J,l,u,a,z)$ for an exact representation

$$
f(x)=\sum_{j<J}2^{h_j}t_j(x)+2^{-l}E(x)+2^u Z(x),\qquad
-l\le h_j<u,\quad |2^{-l}E(x)|\le2^{-a},\quad |Z(x)|\le2^z .
$$

Exponents and the functions $E,Z$ are integral. Each network $t_j$ sums a product of local sign tables over all edge assignments. A table depends only on the local input and incident bonds. A bond of length $b$ has alphabet size $2^b$. The following rates $C,C'$ are arbitrary positive integers.

* **Four-cycle approximation** ($\mathtt{w499401}$). For every positive integer $\rho$ there are $n_0,\beta$ such that whenever $n\ge n_0(C+C')^3$,
  $$
  R(I;2^{\lfloor n/\rho\rfloor},(C+\beta)n,C'n,Cn,\beta n)
  $$
  holds on the four-cycle with lengths $(p,p,n-p,n-p)$, with $p$ chosen per term. M84683 line 99 takes $\beta=5$.
* **Permutation approximation** ($\mathtt{w159696}$). There is a $K$ such that for all natural $\nu,k_0$ one may choose $k\ge k_0$, a spanning list $g_1,\dots,g_D$ in $V=\mathbb F_2^k$ with $D>0$, and natural $\beta,d$ satisfying $D^\nu\le2^k$, $D\le\beta$, $dD\le K\beta$. There exist $n_0,b$ such that whenever $n\ge n_0(C+C')^3$, every permutation $\pi$ of $V$ admits
  $$
  R(f_\pi;(C+C'+b)n,(C+b)n,C'n,Cn,bn).
  $$
  The network has one edge $(v,i)$ from $v$ to $v+g_i$ with length $dn$. Each vertex has two input letters in $[2^{\beta n}]$. The target requires the second letter at $v$ to equal the first at $\pi(v)$ for every $v$. M12252 lines 98–113 take $K=d=5$, $s=2\nu+k_0+1$, $k=s^2$, $D=\beta=4^s$. The size constraint holds since $2s\nu\le s^2$, and the finite supremum over permutations makes $n_0$ uniform.

The quantifier order differs. In the second branch the number of summands grows only linearly in $n$ for fixed rates, but the network itself can be large. Neither branch supplies a free hypothesis in the final theorem.

**Independent terminal check.** For an $m\times m$ rational matrix $A$, $m=2^n$, suppose $|A_{ij}|\le2^H$ and every entry of $A-I_m/2$ is within $1/(16m)$ of an integer. The $2^m$ column subset sums lie in the sup-norm ball of radius $m2^H$ in the real column space. Any two sums differ in a coordinate where their subset indicators differ. That coordinate is within $1/16$ of a half-integer, so their distance is at least $7/16$. Comparing volumes of disjoint open balls of radius $7/32$ in that space, whose dimension equals the rational rank $d$, gives

$$
2^m\le(1+32m2^H/7)^d\le 2^{(H+n+3)d}.
$$

This implies the weaker $m\le d(H+n+8)$ used at M02841 lines 135–137 and M48715 line 166. In M76981 take $H=h+1+r$. The hypotheses $64rm\le2^s$ and $d\le Rm/2^\Delta$ then force $2^\Delta\le R(h+r+n+9)$, contradicting the strict reverse inequality. This check leaves the construction of $A$ at the required parameters to the source.

### An independent lower bound when the splits agree

The same packing argument proves a restricted version of the main claim. Take $C\ge3$, $N\ge3$ and $J\le D$. For each adjacent flattening of $\sum_j B_j$, permute columns to make the target the identity of size $m=D^2$, then scale the matrix by $2^{CN-1}$. The integer correction stays integral, the target becomes $I_m/2$, and the error is at most $2^{-CN-1}\le 1/(16m)$. Each contraction has at most $D^2$ signed products. Thus the scaled entries are bounded by $2^{(C+3)N}$, and the rank is at least $D^2/((C+5)N+3)$.

Across $01\mid23$, fixing $c,d$ leaves a product of a row function and a column function. Across $03\mid12$, fixing $a,b$ does the same. Rank subadditivity therefore forces

$$
\min\left(\sum_j 2^{2(N-p_j)},\ \sum_j 2^{2p_j}\right)
\ge\frac{D^2}{(C+5)N+3}.
$$

If every $p_j$ equals the same $p$, the left side is at most $JD$. Consequently $J\ge D/((C+5)N+3)$, which also holds trivially when $J>D$. This proves the common-split analogue for every fixed $0<\delta<1$ and all sufficiently large $N$. **The original quantifiers allow different splits.** Just two values $p_1=0,p_2=N$ make both sums at least $D^2$. They demonstrate the limitation of this rank argument, without exhibiting a two-term approximation.

### A packing bound at every positive signal exponent

The preceding estimate uses worst-case accumulation of errors in a subset sum. A shorter selection of columns and a Hamming-distance argument give an independent bound even at $C=1$. For $N\ge4$ and any positive integer $C$, a successful approximation with $J\le D$ satisfies

$$
\min\left(\sum_j 2^{2(N-p_j)},\ \sum_j 2^{2p_j}\right)
\ \ge\ \frac{D^2}{128((C+5)N+2)} .
$$

In particular, with a common split $J\ge D/(128((C+5)N+2))$. For $C\ge3$ the preceding constants are better. Neither bound requires an a priori bound on the integers in the approximation.

**Proof.** Assume $J\le D$. The common-split conclusion holds trivially for $J>D$. Put $m=D^2$ and $q=m/16\ge16$. After the same permutation and scaling, restrict to a principal $q\times q$ block $A$. Its entries have absolute value at most $2^H$ for $H=(C+3)N$, and

$$
A=I_q/2+Z'+E,\qquad Z'\text{ integral},\qquad |E_{ij}|\le\frac{1}{2\sqrt m}.
$$

Indeed $2^{CN-1}$ is integral and the scaled error is at most $2^{-CN-1}$. For uniform independent bits $x\in\{0,1\}^q$ set $r(x)=E(x-\mathbf 1/2)$. Independence gives

$$
\mathbb E\,\|r(x)\|_2^2=\tfrac14\|E\|_F^2\le\frac{q^2}{16m}=\frac{q}{256}.
$$

At least half the words have $\|r(x)\|_2^2\le q/128$. Greedily choose from these words, removing a Hamming ball of radius $q/4$ after each choice. Such a ball has size at most $3^{q/4}(1+1/3)^q\le 2^{13q/16}$, by weighting the binomial sum by $3^{-k}$ and using $3^{12}>2^{19}$. There are therefore at least $2^{3q/16-1}\ge 2^{q/8}$ chosen words.

For two distinct chosen words $x,y$, at least $q/4$ coordinates of $(I_q/2+Z')(x-y)$ are half-integers of absolute value at least $1/2$. The Euclidean norm is at least $\sqrt q/4$. Subtracting the bound $2\sqrt{q/128}$ on $\|r(x)-r(y)\|_2$ leaves more than $\sqrt q/16$. Hence $Ax,Ay$ have sup-norm distance at least $1/16$.

All these points lie in a ball of radius $q2^H$ in the column space. Packing open balls of radius $1/32$ in that space, of real dimension $d$, gives

$$
2^{q/8}\le(1+32q2^H)^d\le 2^{((C+5)N+2)d}.
$$

The full matrix has rank at least $d$. Applying the two cut upper bounds proves the estimate for $J\le D$. This argument is independent of the released proof and has not been formalized in Lean.

## From separation to the plane

1. **Comparison.** M64375 lines 44–59, 79–82 and 134–141 define signed restriction modulo integers, the threshold class $O$, the asymptotic order `w451035` and monotonicity `v974137` for nonzero integral tensors. The quantifiers are $\forall\eta>0\ \exists n_0\in O\ \forall C\ge1\ \forall n\ge n_0(C)\ \forall\theta\in\mathbb R\ \exists J\le e^{\eta n}$ and a decomposition of the tensor powers at error $e^{-Cn}$. Here $O$ abbreviates its set of real-valued functions. In `w873584` (M82827 lines 30–32), $O$ permits every function. A threshold may be chosen after $\eta$ and before the rate, power and phase.
2. **Four-point separation.** M84683 lines 17–67 (`w404808`, `w026558.w481863`) yield `w219943 w724855.v233276`. This is a comparing valuation on four labels with $d_{02}+d_{13}>\max(d_{01}+d_{23},d_{03}+d_{12})$ (M64375 lines 150–151). If no such valuation existed, order separation (M00329 lines 32–35, M83509 lines 101–152) would put the opposite pairing below the direct sum of the other pairings (M22308 lines 14–54). Expanding powers of this sum into binary choices and padding the last block gives four-cycle approximations (M22308 lines 123–137, M84683 lines 23–51). Substituting $\eta=\delta\log 2$, rate $2C+1$ and phase $2^{-CN}$ makes $J\le2^{\delta N}$ and $e^{-(2C+1)N}\le 2^{-2CN}$, a contradiction on the unbounded set of hard sizes.
3. **A flat.** M16933 lines 14–18 (`w219943.w284285`) extend the valuation to a space with interpolating segments (M73617 lines 184–186). If all relevant normalized distance derivatives had magnitude at least one, the four-point inequality would hold (M19399 lines 13–15, 59–78). Its failure supplies an interior derivative $-\cos\theta$ after normalization, $0<\theta<\pi$. M19399 lines 80–85 and M63361 lines 27–38 invoke the planar construction in M18208 lines 153–188. This gives `w303269 O`, hence `w873584` for unrestricted thresholds.
4. **Homogeneity.** The identifier is `Flat.v951689` (M51174 lines 87–89). The source contains no `w951689` in project 13. It gives a homogeneous $G\le F$ pointwise with $\forall O,\ \mathrm{Comp}_O(F)\Rightarrow\mathrm{Comp}_O(G)$. The preservation is one-way. M39428 lines 16–97 take the limit of $F(T,sy)/s$ as $s\downarrow0$. Convexity and vanishing at the origin bound these monotone quotients, and rescaling gives homogeneity.

## Two declarations named w549186

M19771 lines 13–14 package the entire implication in one expression.

```lean
theorem w026558.w549186 (h : w026558) : Nonempty w039973 :=
  w303269.w549186 h.w481863.w284285
```

The inner `w303269.w549186` (M59042 lines 77–89) starts with `w873584`. It forms the closed family $K$ of homogeneous comparison flats (`w474805`, line 14) and uses compactness and Zorn to choose a pointwise **minimal** member $F$ (M51174 lines 69–79, 93–124). No least element or uniqueness follows. The structure `w039973` requires closedness, homogeneity, membership, minimality and the following inequality. Comparison is a property of this specific construction of $K$.

For each finite test list $L$ with labels in the unit disk and $\delta,\kappa>0$, one real $C$ works uniformly in the subsequent variables (M82827 lines 34–51). Take a nonzero integral $T$ with unit-disk labels, supported on a box with $\sum_i\log|A_i|\le N$ for real $N\ge1$. Require $v\le G(T)$ for every $G\in K$ satisfying $G(l)\le F(l)+\delta$ on $L$. For a fixed finite prime set $S$ and fixed real $s,H$, suppose that for arbitrarily large $m$ there are exponents $b_p\in\mathbb N$ and integral tensors $Y_p$ with

$$
T^{\boxtimes m}\equiv Y_p\pmod{p^{b_p}},\quad |Y_p|\le e^{Hm},\quad
Y_p\ne0\Rightarrow F(Y_p)\le sm,\quad
|T^{\boxtimes m}| e^{CNm}\le\prod_{p\in S}p^{b_p}.
$$

Absolute bounds hold entrywise. The conclusion is $v-\kappa N\le\max(s,0)$. The exponents and witnesses may vary with $m$. This agrees with Definition 8.6 with these quantifiers made explicit.

* M98293 lines 44–55 and 82–98 use coprime denominators to approximate each phase modulo integers. M59938 lines 124–149 convert the congruences to `w407020` (lines 18–21), paying an arbitrarily small loss in $\max(s,0)$ and $H$, then allow restriction to the support box.
* The quantitative step `w131036` (M59042 lines 41–75) combines a finite discretization and auxiliary tensor from `w814154` and `Liouville.w103917` (M56687 lines 79 ff.) with `Flat.subst` (M59938 lines 72–119). Its lower estimate uses the separate large-alphabet half-indicator bound `w296995` (M20778 lines 49–88). Using $\kappa/2$ in the outer step absorbs the conversion loss since $N\ge1$.
* The certificate is used concretely in M31534 lines 73–78. Minimality supplies finite tests via `w039973.w883009` (M51174 lines 136–156), then the proof calls `C.liouville`.

**Support integral.** The identity `w646672` (M11587 lines 87–90, ULAM Theorem 8.4) is absent from the transitive module imports of M91195, M84683, M16933, M59042 and M19771. M19771 separately imports M03577, which proves the nonempty version at line 165. The wrapper above never invokes that identity. The later M38209 line 86 explicitly rewrites with `w646672` twice. The source therefore supports a later role for the integral in the prime estimates. The comparison argument itself is traceable through separation and the four-point geometry.

**A finer dependency check.** Testing all four names in exported proof terms shows that even the integral definition is absent from the comparison and Liouville proofs. Both branches reach the nonempty case `Flat.w385255`. The global height uses the all-finite version `w190916.w385255` in M03774. The local estimates use the parallel extension `w495053.w646672` in M11587. See [the four-column table](support.tsv).

### A checked refinement of the Liouville conclusion

There is a distinction between the structure type and the witness chosen in M59042. A value of `w039973` has closedness, homogeneity, minimality and a Liouville inequality. The field list by itself does not assert that every flat in the family compares tensors. To make the construction explicit, [FlatCheck.lean](FlatCheck.lean) adapts the last step of M59042 and checks

```lean
∃ C : w039973, C.K = w474805 ∧ C.F.v974137 w724855.v233276
```

Here `w474805` is exactly the set of homogeneous comparison flats for unrestricted thresholds. The argument keeps the family's identity through the choice of the minimal flat. It uses the release's quantitative estimate and congruence conversion. No new assumption is introduced. [Lean 4.34.1 output](flat-check.log) records the three standard axioms for separation, the resulting plane, the expanded pointwise minorant, this refinement and both original implications. This additional theorem belongs to the audit.

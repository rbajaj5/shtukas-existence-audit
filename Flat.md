# From the four-cycle bound to a Liouville flat

Source audit of [ULAM, §§8.1–8.7](https://www.ulam.ai/archive/shtukas-over-spec-z.pdf#page=20). Locations below refer to `Arithmetic/project-13/src/P/Mxxxxx.lean` in the [archived release](https://github.com/AndrewVSutherland/alpoge-anon-claude/tree/d4095ece07abc1a29b3b774a14932f72dc158b13/original). The default namespace is `w357961`. This appendix traces the source and independently checks selected mathematical steps. Kernel results must be read from the separate build record.

## What the lower bound says

Write $[m]=\{0,\dots,m-1\}$, $D=2^N$, and $I(x)=\mathbf 1[x_0=x_2,\ x_1=x_3]$ on $[D]^4$. In M32970 lines 11–30, each summand independently chooses $0\le p\le N$, $h\in\mathbb N$ and four tables with entries in $\{-1,0,1\}$. Its value is

$$
B(x)=2^{-h}\!\sum_{a,b<2^p}\sum_{c,d<2^{N-p}}
 A_0(x_0,a,c)A_1(x_1,a,d)A_2(x_2,b,d)A_3(x_3,b,c).
$$

The predicate `w746401 N J θ acc` asks for $J$ such terms and one integer-valued function $Z$ with $|\theta I(x)-\sum_j B_j(x)-Z(x)|\le\mathrm{acc}$ at every input. The proposition `w026558` asserts that some real $\delta>0$ and natural $C$ work for arbitrarily large $N$ so that **every** natural $J\le 2^{\delta N}$ fails this test at $\theta=2^{-CN}$ and $\mathrm{acc}=2^{-2CN}$. The first number scales the signal. ULAM p. 23 calls both numbers accuracies. There is no explicit exponent or eventual lower bound in this statement.

**Independent upper bound.** Set $p=\lfloor N/2\rfloor$, $b_0=2^p$, $R=2^{N-2p}$. Encode $x_0,x_2$ as triples in $[R]\times[b_0]^2$. Index the terms by $(r,j)\in[R]\times[D]$ and take $h=CN$. Use the four indicator tables

$$
[x_0=(r,a,c)],\quad [x_1=j,\ a=d],\quad
[x_2=(r,d,b)],\quad [x_3=j,\ c=b].
$$

Interpret a triple with an out-of-range coordinate as false. Each hit has exactly one contributing term and one bond assignment. This realizes $2^{-CN}I$ exactly with $J=RD\le 2D$ and $Z=0$. Thus $\delta\le1$. Also $C=0$ is impossible since one could take $J=0$ and $Z=I$. A single legal term at $p=h=0$ can already give $[x_0=x_3][x_1=x_2]$ by copying the two bond indices. Its $01\mid23$ matrix is a permutation of rank $D^2$. This rules out reading a summand as rank one across that cut.

## Where the contradiction occurs

The proof at M91195 lines 10–11 is exactly

```lean
theorem w423685 : w026558 :=
  Classical.byContradiction fun h => v211985 (v816579.w091369 h) (v816579.w761452 h)
```

* M37296 lines 26–67 use failure of the bound to exclude a comparison flat with thresholds bounded above by a constant times $C^3$ (`w630478`, M84683 line 72). The implication `w219943.w284285` then rules out the corresponding strict four-point separation. This direction needs no prior flat existence.
* M84683 line 94 and M12252 line 98 convert that failure into two simultaneous approximation statements. M95262 lines 13–39 define them. The first (`w499401`) concerns four-cycle approximations with bounded dyadic exponents, residuals and integer carries. The second (`w159696`) concerns routing every permutation of a binary vector space through edges from a spanning family, with quantitative bounds.
* M22157 lines 19–48 (`v211985`) combine those statements. The final call `w400053` uses `v205952` (M89301 line 65) and `v523691` (M31428 line 19). M04558 lines 148–151 combine two low-rank errors via `w341364` and finish with `w415100` (M76981 lines 103–149). The large intervening constructions are imported proof obligations for this review.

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

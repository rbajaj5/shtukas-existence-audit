# From the Liouville certificate to arithmetic existence

This appendix follows project 13 of the 12 December release. Locations are in `Arithmetic/project-13/src/P/Mxxxxx.lean`. The default namespace is `w357961`. The paper references are [§§5, 7, 8 and 18](https://www.ulam.ai/archive/shtukas-over-spec-z.pdf). The argument below distinguishes mathematical checks from the source's use of imported lemmas. The final two sections link to the local Lean checks.

## What the certificate contributes

The comparison flat yields a certificate by `w303269.w549186` (M59042, lines 77–89), using `Flat.v951689` (M51174, line 87), closedness and a minimal element. The composition with the lower bound is `w026558.w549186` (M19771, lines 13–14). The field `minimal` of `w039973` means no strictly smaller member of the closed family, without asserting a least element. The size bound in `w048932.w185712` uses a box containing the support, with the sum of log side cardinalities at most $N$ (M64375, lines 103–106, 141). The conclusion of the finite-prime test is $v-\kappa N\leq\max(s,0)$, with a constant chosen **after** the finite list and positive tolerances and **before** the tensor, $N,v,s,H$ and finite prime set. The congruences are for arbitrarily large tensor powers with a simultaneous choice of prime data at each power (M82827, lines 34–51).

Two separate inputs meet in `v174784.v452872` (M27339, lines 16–32).

1. **Global height.** Positive homogeneity of the chosen flat suffices for `v174784.w786512` (M71855, lines 17–40). The result `w525525` provides a mass-one rational system, Gaussian laws for comonotone pairs, disjoint addition and independence, and a link to tensor values (M53265, lines 40–63). The link uses the ordered filter `atTop.curry (hyperfilter ℕ)` on $(L,j)$. This does not assert a joint limit along arbitrary sequences. For a finite full system $s=(v,x,\beta)$, `w445076` is
   $$
   J(s)=\int_{\mathbb R}\left[\dim\left(\bigvee_i v_i F(x_i)^{b-\beta_i}\right)-|\rho|\mathbf{1}_{b<0}\right]db .
   $$
   Here $v_i$ acts by column image. Fullness requires every standard basis vector as a column. These Lean systems use **integer matrices**. Binary coordinates have size two and the path predicate `v887503` additionally imposes $x(t)=\bot$ for $t\leq0$ (M17294, lines 22–32, 50–65 and M64137, lines 17–23, 72–73, 100–109). Integrability is supplied in M21999, lines 19–28.

2. **Local heights.** Minimality gives finite tests controlling $F(x)$ from below in `w039973.w883009` (M51174, lines 136–156). The substantive call to `C.liouville` occurs in `w101044` (M31534, lines 50–58, 73–78, 99–109). Under its additional size, order and value-drop hypotheses it bounds $(1-\kappa)\sum_{\ell\in S}b_\ell\log\ell$ by $h+\log R$. This estimate feeds `w905533` and `v986516.w889596` (M44211, lines 106–end), then `w771808`, `w050328` and `w551661` (M07424, lines 13–end). The local tensor value `w816101` involves three infima, over decompositions with $\ell$-adic orders, normalized tensor powers, and auxiliary tensors with their flat value subtracted (M18939, lines 12–32). M96901, lines 87–112, gives domination for nonzero integral tensors and the shift by $-1$ under multiplication by $\ell$ for positive $L$.

   The weighted prime estimate passes through `w620324` (M75012, lines 138–173), `w417961` (M13137, lines 73–115), and `w863945`, `w901995`, `w017852` (M96901, lines 114–194). This gives bounded local candidates and the finite-test entropy inequality. In particular `w138705` uses an ultralimit `w928997.q` (M30288, lines 16–35). **The candidates are intermediate.** In `w994856`, `w872582` obtains additive, diagonally normalized functionals using `w053218` (M10205, lines 15–57 and M69925, lines 95–99). Then `w903411` takes an ultrafilter over finite coordinate sets, jump levels and prime sets to obtain one family $\Delta$ (M77502, lines 22–36). There is no uniqueness assertion.

The output `w988133` includes $\Delta_\ell\le J$, the shift rule $(v_i,\beta_i)\mapsto(\ell v_i,\beta_i+1)$ **when both systems are full**, and, for each finite prime set $P$ and $\epsilon>0$, a supported nonnegative matrix $w$ with unit row sums and column sums in $\partial_\beta J$ satisfying

$$
\sum_{\ell\in P}\log\ell\,(J-\Delta_\ell)
\leq \sum_{j,i}\left(w_{ji}\log|v_{ji}|-w_{ji}\log w_{ji}\right)+\epsilon .
$$

Zero-weight terms contribute zero. The matrix may depend on the system, $P$ and $\epsilon$ (M64137, lines 127–150, 173–181). `w666273` packages the two inputs into `w016441 = Nonempty v827334`. The bare theorem `w439130.G.w148654` composes the certificate with `v174784.v452872` (M14770, lines 5–10).

## What changes before the arithmetic object exists

The composite `w811547` (M27266, lines 64–68) takes **a model** $m$, so one eliminates the preceding nonemptiness proof. The intermediate steps matter because the initial heights have a narrower domain.

| Source | Transformation |
|---|---|
| M24562, lines 19–35 and M17735, lines 16–18 | `m.w879574.w347637` generalizes binary coordinates to sizes $n+2$ by pullback limits. For filtration and local limits see M01845, lines 46–49 and M55900, lines 44–55, 110 onward. |
| M42833, lines 15–18 | `w915910.w457598` uses `w425382` (M36796, lines 19–21) to reach all admissible paths via lifts. It obtains a generated realization by `w887255.v153612` (M59794, lines 102–107). The output is `w722610` (M64361, lines 15–32). |
| M35659, lines 16–23 | `w722610.w912216` uses `w211254` (M81179, line 124 onward), a hyperfilter limit and another realization. The result `v359527` adds general pairwise Gaussian laws and replication identities for global and prime heights (M02596, lines 16–32). |
| M27266, lines 18–62 | `v359527.w606551` packages `Z.w554418` (M58573, lines 46–59), independence and density, the local structures from `w391324` (M53721, lines 20–58), the product inequality `w909562`, and reductions from `w826864` (M80899, lines 17–20). These first use `w683437` over $\mathbb F_p$ and then extend scalars to $\overline{\mathbb F}_p$. |

**Check of (A5).** The finite-prime inequality for heights is used explicitly as `Z.model.w071617.star` in M58771, lines 130–169. Compactness removes the tolerance and maximizing the continuous objective gives a *single* weight matrix for all the finite tests (M09626, lines 52–80). M52081, lines 17–37, passes to the relative-index limits and uses the supremum over finite prime sets. In `v746865.w626813` (M32461, lines 44–51) the matrix is $[I\mid v]$. Support forces the left block to be diagonal. Its column sums fix that diagonal to $\dim U_j$. Hence the right block has row sums $1-\dim U_j$, and the omitted block contributes exactly $\sum_j\eta(\dim U_j)$. The right side uses `ENNReal.ofReal`, matching the positive part in the paper. Lines 52–63 require (A6) for the reductions. The extra Frobenius condition requires the separate replacement in M30167.

## Independent check of the two height questions

The [paper, pp. 20 and 54](https://www.ulam.ai/archive/shtukas-over-spec-z.pdf#page=54), leaves convexity and context invariance under discussion. M78255, lines 60–91, supplies both for the constructed model.

**Convexity for any full system.** A short argument extends the integer-matrix check in `w671240` (M21999, lines 54–60) to the field-valued systems of Definition 7.2. Quantize each decreasing filtration on the grid $k/m$ for $-m^2\le k\le m^2$, replacing the lowest step by the whole space. Give its column image $U_{ik}$ the weight $a_{ik}=k/m+\beta_i$. At threshold $b$ take the join of images of weight at least $b$. The rank $r(A)=\dim\bigvee_{e\in A}U_e$ is increasing and submodular by the dimension law and inclusion of the join on the intersection in the intersection of the joins. Fullness gives $r(E)=|\rho|$.

For each ordering $\pi$ of these finitely many images let $d^\pi_e$ be its marginal rank increments. Diminishing returns gives $\sum_{e\in A}d^\pi_e\le r(A)$, with equality for prefixes. Subtracting $|\rho|\mathbf{1}_{b<0}$ and integrating the threshold inequality shows that the grid height equals $\max_\pi\sum_e a_e d^\pi_e$, attained by decreasing weight order. This is convex. For fixed $\beta$, write $d$ for the true rank function and $d_m$ for the grid rank. On $[-m+\|\beta\|_\infty,m-\|\beta\|_\infty]$, rounding thresholds upward gives $d(b+1/m)\le d_m(b)\le d(b)$ except possibly at the endpoints. Thus the integral error there is at most $|\rho|/m$. Below this interval the lower bound persists, so the error is at most $|\rho|-d(b+1)$ for $m\ge 1$. Above it the upper bound persists, so the error is at most $d(b)$. These tail bounds are integrable at their respective ends by the Gaussian marginal tails and the unit columns. Pointwise convergence preserves convexity. Empty systems are immediate. This argument is mathematical, without a new Lean formalization.

**Context.** For integer-matrix systems, `w237225` (M89541, lines 22–25) gives an upper bound after adjoining a common filtration $z$. Under independence, `w600179` (M04108, lines 19–29) gives the exact increment $|\rho|\,\mathrm{mean}(z)$, zero for a centered Gaussian. M78255 uses the model’s `prod` field to get this independence. The same reasoning covers the constructed arithmetic model. It does not establish the reverse inequality from (O1)–(O7) alone. Neither this distinction nor the independent convexity argument supplies a replacement for the imported local realization or compactness proofs.

## Local Lean check of the order of choices

[HeightsCheck.lean](HeightsCheck.lean) proves `simultaneous_heights` from the released lower bound. It keeps the certificate, the global model with its tensor link, and one entire family of local heights outside the universal quantifiers over full systems, finite sets of primes and positive tolerances. It then expands the finite-prime estimate and builds the binary model from that same data. The auxiliary slopes and weight matrix occur after the prime set and tolerance. The original definition also imposes the local height laws, scalar shift and domination for every prime.

[Lean 4.34.1 output](heights-check.log) lists the three standard axioms for these two checks and the four original declarations `w786512`, `w994856`, `w666273` and `v452872`. These checks reuse the imported constructions. They verify that their outputs fit together with the claimed quantifiers.

## Arithmetic existence before Frobenius

[ArithmeticCheck.lean](ArithmeticCheck.lean) builds Theorem 5.6(i) directly from `w423685` via the Liouville implication, binary existence and `w811547`. It does not import the final replacement or the consumer. The [local output](arithmetic.log) shows the elaborated construction, the complete product-inequality field, and the axioms of the auxiliary checks and key original theorems. Lean also checks the precise reduction inclusion and bound, with the relative index on the reduction side bounded by the specialization error at the same prime. This isolates arithmetic existence before imposing the all-matrix condition.

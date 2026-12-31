# What exists in Theorem 5.6?

The [paper, pp. 12–15](https://www.ulam.ai/archive/shtukas-over-spec-z.pdf#page=13), gives a name to an existential proposition. The exact target isolated from the original release is

```lean
∃ A : w357961.v746865, w439130.w906888.w347031 A
```

There is no parameter for a number field, no uniqueness claim and no asserted equivalence of categories. In the following crosswalk all source references are to project 13, under `src/P`. The mapping compares the signatures and the operations used in the proofs. It does not assert a formal equivalence to a separately implemented version of the prose.

## From entropy to the six arithmetic conditions

| Paper | Original declaration and interpretation |
|---|---|
| Real dimension | M03434, lines 13–32 imposes a relative index, additivity, compatibility with matrix images and preimages, separation, completeness and finite mass. M96269, lines 19–28 defines dimension as the real value of the index relative to zero and obtains modularity, strict monotonicity and monotone limits. This dimension need not be vector-space dimension. |
| Paths and pairing | M64137, lines 48–94. The average of minus the natural logarithm of class density is exactly Shannon entropy by grouping points in each class. Quantile thresholds use a supremum. The endpoint at entropy zero has measure zero. The common-support predicate compares **every pair** of levels. |
| (A1), including (O1)–(O7) | M35644, lines 23–41, `w058570` over the rationals, unit mass, relabeling action, `chain`, `normal`, `scale`, `add`, `lift` with the distance identity, and `power`. The field assigning filtrations is total on paths but its laws use admissible paths. The replication test is a join of column images. |
| Gaussian law | M17294, lines 43–47 and M64137, lines 198–200. For independent standard normals $Z,W$, the two coordinates are $pZ,qZ+rW$. The three prescribed entries of the covariance matrix are $p^2,pq,q^2+r^2$. A positive semidefinite Gram matrix has such a factorization, also when the first variance is zero. The separate `normal` field for general pairs has existential coefficients. It does not impose this particular entropy covariance on all pairs. |
| (A2), (A3) | M32461, lines 26–29, `prod` and `dense`. M17294, lines 15–18, 34–41 imposes multiplicativity on the row and column intersection for constructible subspaces from disjoint supports. Density uses the dimension metric. |
| (A4) | M32461, lines 29–43. Each prime has a scaled local model, purity, rank agreement, compatibility under sums, pullbacks, images and the action. Image compatibility is an inclusion. The continuous map to the local metric space and its finite-step supremum law are inside `w877358` in M18843, lines 25–37. |
| (A5) | M32461, lines 44–51. The all-prime sum is nonnegative and the objective is truncated at zero. The identity block accounts for the extra entropy term. See [Heights](Heights.md). |
| (A6) | M32461, lines 52–63 and M48605, lines 16–28. The order maps preserve dimension, admissible steps, actions and direct sums. Integer-matrix images have inclusion and a local relative-index error bound. Equality for all images would be stronger. |

## The independent Frobenius step

Write $K=\mathbb F_p$ and $K'=\overline{\mathbb F}_p$. M32461 line 18 defines `w637941` using `AlgebraicClosure (ZMod p)`. M69616 lines 22–27 quantifies over matrices with **entries in $K'$**, all finite source and target index types, and every distinguished rational subspace $S$. The claim is

$$
\dim\big(t^{(p)}\operatorname{red}_p S\big)=\dim\big(t\operatorname{red}_p S\big),\qquad t^{(p)}_{ij}=t_{ij}^{p}.
$$

The images need not be the same subspace. The appearance of $K'$ is essential because the analogous test over $K$ is automatic.

1. **Restrict.** M39454 lines 157–207 and 240–307. `w488772` packages the given reduction, then `w977193` restricts it to $K$ through an order isomorphism of the distinguished lattices. The scalar action changes. The numerical dimension, filtration steps and required inequalities are transported.
2. **Extend again.** M88240 lines 16–53. `w322504.w332460` constructs a base change by completion, using `w078251`, `w581068` and the regular-representation identity `w793853`. Its field `reg` computes image dimension for a matrix over a finite intermediate field $E$ after multiplying by $[E:K]$. Over $K$ the corresponding matrix is the block matrix of multiplication by its entries on copies of $E$. Equivariance is supplied by `BaseChange.w677320` at line 122. Existence of this completed structure and the action lift rely on the imported development.
3. **Check the equality.** M39454 lines 320–326 and 354–371. Every finite matrix has entries in some finite intermediate field $E$. Write $xe_j=\sum_i a_{ij} e_i$ in a $K$-basis. Applying $\phi(x)=x^p$ gives $\phi(x)\phi(e_j)=\sum_i a_{ij}\phi(e_i)$ because $a_{ij}\in K$. Thus the multiplication matrices of $x$ and $x^p$ in the two corresponding bases coincide. Apply `reg` twice to obtain equal right sides and cancel the positive degree. This proves the numerical equality conditional on the base-change formula. In the formal argument `w455497` uses $|K|$ and M30167 reduces this to $p$.
4. **Choose simultaneously.** M39454 lines 373–391, `w074383`, transports the filtration, action and both parts of the integer-image condition to a new reduction. M30167 lines 10–22 obtains the witness at each prime (`w928681`) and chooses one (`w656312`). Lines 24–35 replace only `res`, `red` and the five compatibility fields. All fields in (A1)–(A5) are inherited. `w391135` invokes the specification of the choices, and `w487609` is the implication from nonemptiness of arithmetic objects to the existential target.

This proves the logical form “for every arithmetic object there is a replacement.” No invariance of the **original** reduction follows. For ordinary subspaces over a perfect field the kernel test characterizes descent to the prime field, as in [the finite comparisons](COMPARISON.md). In an abstract dimension lattice the needed test matrix with prescribed kernel may not exist.

## Endpoint and remaining obligations

The exact proof supplied in M30189 lines 22–23 uses `w487609 (G.w148654.elim w811547)`. Its three inputs account for the [export closure](Export.md). M70586 lines 57 onward takes the resulting proposition as its first hypothesis and then takes several other arguments. No part of this audit promotes those later applications to an independent mathematical proof. Identifying the numerical structure with a particular geometric object would require further work beyond these field checks.

**A limit on the prose conclusion.** The comment on p. 54, question (2), suggests that replacement shows nonuniqueness. The displayed construction has no inequality or nonisomorphism conclusion. In a singleton class with a good reduction, the identity operation already satisfies the logical replacement statement. That is a countermodel to the inference from replacement alone, not a model of the arithmetic axioms. Multiple inequivalent realizations would need a separate argument.

## Result of the source check

[Audit.lean](Audit.lean) ran against the three original source roots. [Lean's output](audit.log) prints the two terms and the definition of the replacement. The following facts were checked locally.

* `frobenius_test` unfolds the all-matrix equality by definitional equality. The quantified matrices have entries in the algebraic closure and the map on each entry is the prime power.
* `preserved` and `replacement` retain the rational object, all prime models, specialization and the actions at the primes. Ordinary equality works after reducing the explicit replacement. Heterogeneous equality lets the existential version compare fields whose types depend on the chosen object. The proofs reduce to reflexivity on those fields. The remaining laws in (A1)–(A5) are propositions.
* `exists_expanded` starts at the original lower bound and composes the comparison, Liouville, binary and arithmetic implications. `exists_original` uses the exact argument of the later consumer. Both produce the same proposition. Neither statement assumes the conclusion of that consumer.

All 30 final axiom queries returned exactly `propext`, `Classical.choice` and `Quot.sound`. This verifies the types and the compositions. The mathematical review above still relies on the imported construction of base change and its regular-representation identity.

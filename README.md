# Shtukas over Spec ℤ · existence audit

**Existence audit, 31 December 2026.** [Short note](Audit-note.md) · [Build status](STATUS.md) · [Exact Lean source](Source.md) · [Proof graph](Export.md) · [Tensor argument](Flat.md) · [Heights](Heights.md) · [Frobenius](Frobenius.md) · [Finite comparisons](COMPARISON.md)

**Lean accepted the numerical existence argument in Theorems 8.7 and 5.6.** Both the [expanded proof and the original subterm](audit.log) passed with just `propext`, `Classical.choice` and `Quot.sound`. The independent mathematical arguments here cover selected steps. They leave the general mixed-split bound and substantial parts of the height and base-change constructions to the formal development.

The [ULAM paper](https://www.ulam.ai/archive/shtukas-over-spec-z.pdf#page=23) describes results from the 12 December release. All [14 archived files](https://github.com/AndrewVSutherland/alpoge-anon-claude/tree/d4095ece07abc1a29b3b774a14932f72dc158b13/original) match the published hashes. The [MIT original-release logs](https://math.mit.edu/~drew/alpoge-anon-claude/release/project-13/) are external evidence. Two local checks cover existence.

* Lean 4.34.1 [rebuilt all 1,707 project modules](existence-build.log) in the union of the three relevant import graphs. This includes unused imports. The [original lower bound](bound.log), [arithmetic existence](arithmetic.log) and both [final compositions](Audit.lean) were checked separately.
* Nanoda checked [98,372 declarations](nanoda.log) in the corresponding proof closure from MIT's export and then [98,373 including the isolated existence proof](existence.log). The latter run checks the original subterm without importing its consumer.

## Findings

* `w746401` is a positive approximation predicate. `w026558` rules it out for every $J\le 2^{\delta N}$ along an unbounded sequence of $N$, for some $\delta>0$ and natural $C$. The target is opposite-pair equality scaled by $2^{-CN}$. The sole tolerance is $2^{-2CN}$. Terms are four-cycle contractions with independent splits and dyadic coefficients, modulo an integer table.
* The source has **two** implications ending in `w549186`. The homogeneous minorant is `Flat.v951689`. An [additional Lean proof](FlatCheck.lean) keeps the comparison property of the chosen minimal flat explicit. The comparison argument passes through strict four-point separation. The [support integral](support.tsv) first enters the height arguments. The global and local branches use different extensions of the same nonempty lemma.
* `w148654` gives the binary model. `w811547` constructs the arithmetic object. The last step **replaces the reductions**. Its output is equality of image dimensions after entrywise Frobenius for every matrix over the algebraic closure. Calling this numerical structure a shtuka follows ULAM's terminology.
* An exact signed construction with $2^N$ terms forces $0<\delta<1$ even at odd sizes. The independent arguments here also cover the [common-split lower bound](Flat.md) for all positive integers $C$, the terminal rank obstruction, selected height identities and finite controls. The full mixed-split proof and the constructions of the local models rely on the formal development. This audit makes no claim about ABC, GRH or Artin holomorphy.
* In [the comparison](COMPARISON.md), the log factor from Langlands-Local-Information equals a sum of differences of one-row (A5) objectives. The Witt carry vanishes for those rows at odd primes. The Gaussian-prime unit-root congruence translates to a block of Witt digits, tested in 18 cases.

## Dependency graph

Arrows indicate mathematical prerequisites, with intermediate lemmas grouped. The [import list](imports.tsv) uses the opposite convention, consumer first.

```mermaid
flowchart TD
  A["Two consequences of failure"] --> B["Contradiction · v211985"]
  B --> C["Lower bound · w423685"]
  C --> D["Separation · w481863"]
  D --> E["Comparison flat · w284285"]
  E --> F["Homogeneous minorant · v951689"]
  F --> G["Minimal flat and Liouville inequality · w303269.w549186"]
  G --> H["Global height · w786512"]
  G --> I["Local prime estimates"]
  Q["Nonempty support · Flat.w385255"] --> R["All finite types · M03774"]
  R --> H
  Q --> J["All finite types · M11587"]
  J --> I
  H --> K["Local heights · w994856"]
  I --> K
  K --> L["Binary model · w666273 and v452872"]
  L --> M["Arithmetic object · w811547"]
  N["Restriction and base change · w074383"] --> O["New reductions · w905805 and w391135"]
  M --> O
  O --> P["Numerical existence · w487609"]
```

## Reproduce

From this directory run `python3 compare.py | diff -u compare.txt -`. From a clean extraction of `Arithmetic/project-13`, using Lean 4.34.1 and its supplied manifest, run the following with `AUDIT` pointing to this directory.

```bash
python3 "$AUDIT/inventory.py" reproduced
diff -u "$AUDIT/modules.tsv" reproduced/modules.tsv
lake exe cache get
lake build +P.M91195
lake env lean "$AUDIT/Bound.lean"
lake build +P.M19771
lake env lean "$AUDIT/FlatCheck.lean"
lake build +P.M27339
lake env lean "$AUDIT/HeightsCheck.lean"
lake build +P.M27266
lake env lean "$AUDIT/ArithmeticCheck.lean"
lake build +P.M14770 +P.M27266 +P.M30167
lake env lean "$AUDIT/Lower.lean"
lake env lean "$AUDIT/Audit.lean"
```

The [source recovery guide](Source.md) includes a script to fetch the pinned archives. For the proof-body dependencies, see the [103 named checks](bridges.tsv). The [verification record](STATUS.md) distinguishes the original build from the separate existence checks.

# Local verification status

2026-12-31 21:09 UTC

**1697 of 1707 project modules** have local compiled outputs in the existence import graph. The [compiled module list](compiled.tsv) records the local public .olean files with completed Lake traces. Their hashes identify this run only. Counts exclude Mathlib. Rows overlap because modules share imports.

| Milestone | Compiled / needed | Target module |
|---|---:|---|
| P.M32970 · Predicate | 1 / 1 | present |
| P.M91195 · Lower bound | 342 / 342 | present |
| P.M16933 · Four-point to flat | 83 / 83 | present |
| P.M19771 · Liouville implication | 131 / 131 | present |
| P.M27339 · Binary construction | 639 / 639 | present |
| P.M14770 · Binary existence | 1593 / 1593 | present |
| P.M27266 · Arithmetic construction | 424 / 424 | present |
| P.M30167 · Frobenius replacement | 1045 / 1055 | pending |

Pending project files include `P.M03917`, `P.M30167`, `P.M31223`, `P.M34801`, `P.M44363`, `P.M47063`, `P.M50729`, `P.M69616`, `P.M88399`, `P.M98778`.

## Lean 4.34.1 source build

Lean compiled the original P.M32970. All four [predicate checks](Lower.lean) passed, including the zero-exponent test. See [local output](lower.log). The archive checks, module inventory and finite Python controls passed.

The original P.M91195 build and [lower-bound check](Bound.lean) passed. See the [Lean output](bound.log).

Lean also accepted the [refined Liouville statement](FlatCheck.lean) preserving the comparison property of the selected flat. See the [axiom log](flat-check.log).

The [simultaneous height check](HeightsCheck.lean) passed, including the construction of a binary model with the same global and local heights. See [Lean output](heights-check.log).

[Arithmetic existence](ArithmeticCheck.lean) passed without the replacement step. See [the original construction and axiom output](arithmetic.log).

The source rebuild is incomplete. The separate Audit.lean run is pending.

Build logs emitted 0 error lines. Early attempts were interrupted during memory pressure and restarted incrementally. The count only covers emitted diagnostics.

## Separate proof replay

The [export scan](Export.md) found 95,439 blocks in the three-root closure and exactly three axioms. Nanoda [rechecked all 98,372 declarations](nanoda.log) in this selection locally. It exited 0 with only propext, Classical.choice and Quot.sound permitted. A [second run](existence.log) also exited 0. It verified 98,373 declarations including the isolated existence proof. The proof and its type were both pulled from the original export.

[Audit and dependency graph](README.md) · [Independent MIT records for the original release](https://math.mit.edu/~drew/alpoge-anon-claude/release/project-13/index.html)

Lake has prepared inputs for P.M98778. They count as completed only after the compiled output and trace are both present.

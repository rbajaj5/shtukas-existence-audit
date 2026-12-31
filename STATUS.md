# Local verification status

2026-12-31 18:47 UTC

**290 of 1707 project modules** have local compiled outputs in the existence import graph. This count excludes Mathlib. A compiled module may contain unused declarations.

| Milestone | Local output |
|---|---|
| P.M32970 · Predicate | present |
| P.M91195 · Lower bound | pending |
| P.M19771 · Liouville implication | pending |
| P.M27339 · Binary construction | pending |
| P.M14770 · Binary existence | pending |
| P.M27266 · Arithmetic construction | pending |
| P.M30167 · Frobenius replacement | pending |

Lean 4.34.1 compiled the original P.M32970. All four [predicate checks](Lower.lean) passed, including the zero-exponent test. See [local output](lower.log). The source rebuild is incomplete. The separate Audit.lean run is pending. The archive checks, module inventory and finite Python controls passed.

The [export scan](Export.md) found 95,439 blocks in the three-root closure and exactly three axioms. Nanoda [rechecked all 98,372 declarations](nanoda.log) in this selection locally. It exited 0 with just propext, Classical.choice and Quot.sound. A [second run](existence.log) also exited 0. It verified 98,373 declarations including the isolated existence proof. The proof and its type were both pulled from the original export.

Build log error count is 0. Earlier attempts were interrupted during sustained memory pressure. The count only covers emitted diagnostics.

[Audit and dependency graph](README.md) · [Independent MIT records for the original release](https://math.mit.edu/~drew/alpoge-anon-claude/release/project-13/index.html)

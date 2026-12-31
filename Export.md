# Dependency audit of the original proof terms

The raw data are the [MIT release export](https://math.mit.edu/~drew/alpoge-anon-claude/release/exports/project-13/AbcInequalityFieldsProved.solution.ndjson.zst) linked in the [original-release report](https://math.mit.edu/~drew/alpoge-anon-claude/release/project-13/index.html). The larger proof is a container for this audit. We take just three roots from the existence subterm inside `P.M30189` lines 22–23.

```lean
w439130.w906888.w487609 (w439130.G.w148654.elim w357961.w811547)
```

The three release constants and their transitive dependencies occupy **95,439 declaration blocks and 3,163,518 directed edges** including standard libraries. The conditional consumer `w014521` takes further hypotheses in addition to existence. The enclosing theorem `w282740` uses all three roots. It lies outside their dependency closure.

## Reading the results

* [Reachability and axiom table](reach.tsv) gives separate closures. The last column tests reachability of the support integral theorem in M11587. The exported lower bound, its proof and both Liouville implications have no such dependency. The local-height construction `w994856` does. The global input `w786512` by itself does not.
* [Shortest paths](paths.txt) run from consumer to prerequisite. For example the route from the local-height theorem to the support identity passes through the actual Liouville estimate `w101044`. This is evidence from expressions, beyond the existence of module imports.
* [Full graph](proof-graph.jsonl.gz) is gzip-compressed JSON Lines. Each row is `[block_id, kind, fully_qualified_names, type_dependency_ids, value_dependency_ids]`. IDs are zero-based declaration-block positions in the full export, so there are gaps. Inductives, their constructors, and recursors are grouped together. The last list includes recursor rules. Self-edges within a block are removed. Reachability counts use the union of both lists. The export includes generated proof helpers.
* The input contained 53,851,060 expression records and 165,047 declaration blocks, including just three axiom declarations. All three roots reach exactly `propext`, `Classical.choice`, and `Quot.sound`. This is an independently computed reference graph on MIT's published proof terms. Parsing it does not type-check those terms or tie them byte-for-byte to a new compilation. See the separate [status](STATUS.md) for local kernel work.

## Reproduce the graph

Use a fresh directory. Set `AUDIT` to the absolute path of this audit. Python 3 with `orjson`, curl, zstd and Bash are required. The first script also writes a large scratch expression array.

```bash
set -euo pipefail
python3 -m pip install orjson
url=https://math.mit.edu/~drew/alpoge-anon-claude/release/exports/project-13
curl -fsSL "$url/AbcInequalityFieldsProved.solution.ndjson.zst" -o original.zst
zstdcat original.zst | python3 "$AUDIT/export_graph.py"
python3 "$AUDIT/closure.py"
diff -u "$AUDIT/reach.tsv" reach.tsv
diff -u "$AUDIT/paths.txt" paths.txt
cmp <(gzip -dc "$AUDIT/proof-graph.jsonl.gz") <(gzip -dc proof-graph.jsonl.gz)
```

Keep Python assertions enabled. The parser requires the uncompressed SHA-256 `c9fc3e0c19eb3a9f962b886ef748be8f2022da2add65e78586f05ce7839048a3`. It checks the expression indices. The graph pass rejects unresolved and out-of-order block references and checks the expected paths. These scripts target this specific export format and digest.

## A separate, scoped replay

Run the following in the same working directory to retain exactly the three-root closure. This extra step keeps the full name and universe tables and remaps expression IDs in order. The selected constants and their types and values are unchanged. It leaves the final composition for the separate Lean file. Consult the build status for the run outcome.

```bash
zstdcat original.zst | python3 "$AUDIT/slice.py" | zstd -T1 -2 -q > slice.zst
zstdcat slice.zst | RAYON_NUM_THREADS=2 nanoda_bin "$AUDIT/nanoda.json"
```

The checker here is the Linux x86-64 binary shipped with Lean 4.36.0, SHA-256 `8241c5e6baa29490aa118d382f97961b208ae730fdb96545c2abed74c9ece5a8`. The source project itself uses Lean 4.34.1.

**Local result.** The first replay exited 0. [Nanoda](nanoda.log) checked **98,372 declarations** in the three-root closure. The graph has fewer blocks because inductive families are grouped. The slice contains 20,816,575 expressions and its uncompressed SHA-256 is `f7becf86dc7b5128199b3163f1c4b67891cf21f18aafb20f02d89adb26ad9ed8`. The pretty-printer can repeat generated variable names. For the distinct roles of θ and acc see [Lean's own printout](lower.log). This type-check uses the original exported proof terms. It is independent of a new source build.

## Replaying the actual composition

The [subterm report](subterm.txt) locates the unique application of `w487609` in the proof of `w282740`. The conclusion is the consequent of `w963912`. These expressions already occur in the original input at 45,192,955 and 20,725,347 respectively. This second pass retains just eight more expression records, and appends one theorem under a new name. It introduces no hypotheses or axioms. The enclosing theorem stays outside the slice.

```bash
python3 "$AUDIT/subterm.py" | diff -u "$AUDIT/subterm.txt" -
zstdcat original.zst | python3 "$AUDIT/slice.py" --compose | zstd -T1 -2 -q > compose.zst
zstdcat compose.zst | sha256sum
zstdcat compose.zst | nanoda_bin "$AUDIT/compose.json"
```

The composed slice's uncompressed SHA-256 is `9bf0bbd769b87c3f2f08bed7e952e9082dc8a709f62578a8d18d1537053006b0`. See [status](STATUS.md) for the checker result.

**Local composition result.** [The second run](existence.log) exited 0 and checked 98,373 declarations, including `AuditNumericalExistence`. In this file the checker abbreviates theorem proofs with underscores when printing. It checked their values. The second replay uses four checker threads. This new name is part of the audit and does not occur in the release.

## Where the support integral enters

Two lemmas separately extend `Flat.w385255` from nonempty to all finite types. The global height uses `v174784.w190916.w385255` from M03774. The local estimate uses `v174784.w495053.w646672` from M11587. Each includes the shared nonempty result, and the binary model reaches both extensions. Earlier separation, homogeneity and both Liouville implications have no dependency even on the named integral definition `Flat.w844658`. This tests names in the proof terms. It cannot exclude a mathematical rederivation of an equivalent fact under another name.

The [four-column table](support.tsv) can be checked without downloading the full export. Each row includes the declaration itself. A 1 means that the column declaration is reachable.

```bash
python3 support.py proof-graph.jsonl.gz | diff -u support.tsv -
```

## Query any block without rebuilding

The [path finder](trace.py) reads the delivered graph with Python's standard library. Run these examples from the audit directory. With one argument it reports the complete closure size and axioms. With two it labels a shortest path as type or value dependencies. Inductive families display their first name. Use a qualified name when a suffix is ambiguous.

```bash
python3 trace.py w487609
python3 trace.py w148654 w423685
python3 trace.py w994856 w646672
python3 trace.py w357961.w026558.w549186 w646672
```

For a dependency of the composed theorem, query each of its three roots. The extra theorem and the downstream consumer are outside this original three-root graph.

## Which dependencies are in the proof bodies?

The [named checks](bridges.tsv) cover 79 positive and 24 negative claims about the graph. For 76 pairs a path follows only references in declaration values. For example, both consequences of failure use the implication from strict four-point separation to a comparison flat. Neither relies on a previously proved instance of the unrestricted lower bound. The remaining three positive pairs need at least one type edge. They link the two consequences to their stated targets and the replacement theorem to its implication type. An absent path concerns the named declaration in this export. It does not rule out an equivalent lemma under another name.

This resolves a possible source of confusion in reading the arrows. The proof of the implication from the lower bound to the Liouville structure does not itself require a proof of the premise. The proof of binary existence supplies that premise. Likewise the construction of an arithmetic object from a binary model and the replacement of reductions are separate implications. The isolated subterm applies all three results.

The [checker](bridges.py) also verifies that every one of the 95,439 blocks is reachable from the three named roots, with all 3,163,518 edges resolved. The rows below are disjoint. Membership includes the roots themselves, type dependencies, definitions and library results.

| Reached from exactly these roots | Blocks |
|---|---:|
| Binary existence only | 22,819 |
| Arithmetic construction only | 6,693 |
| Replacement only | 302 |
| Binary and arithmetic | 8,542 |
| Binary and replacement | 318 |
| Arithmetic and replacement | 5,002 |
| All three | 51,763 |

Run the following on the delivered graph. The checker writes the counts to standard error and the pairwise results to standard output.

```bash
python3 bridges.py proof-graph.jsonl.gz | diff -u bridges.tsv -
```

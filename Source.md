# Recovering the original statement and proof

[Original project 13](https://github.com/AndrewVSutherland/alpoge-anon-claude/tree/d4095ece07abc1a29b3b774a14932f72dc158b13/original) · [MIT hashes](https://math.mit.edu/~drew/alpoge-anon-claude/release/project-13/logs/tarballs.sha256) · [Local status](STATUS.md)

## Original declarations

The audited [PDF](https://www.ulam.ai/archive/shtukas-over-spec-z.pdf) has SHA-256 `9288b5471eaed7db31e592e826bb8657de0a37c0e0dedf5f15ee6d3413ad3ba1`. On p. 23 the identifier is `v951689`. The project-13 search returned no `w951689`.

The following excerpts are from the December 12 source. The first block is in namespace `w357961`, at `src/P/M32970.lean` lines 11–30. The second is in namespace `w357961.v810778`, at `src/P/M91195.lean` lines 10–11. The paper omits the formula for the approximation predicate. Its negation occurs **inside** the quantified lower bound.

```lean
def w747749 (N : ℕ) (x : Fin 4 → Fin (2 ^ N)) : ℤ :=
  if x 0 = x 2 ∧ x 1 = x 3 then 1 else 0

structure w737099 (N : ℕ) where
  p : ℕ
  hp : p ≤ N
  h : ℕ
  table : Fin 4 → Fin (2 ^ N) → Fin (2 ^ p) → Fin (2 ^ (N - p)) → SignType

noncomputable def w737099.v080867 {N : ℕ} (t : w737099 N) (x : Fin 4 → Fin (2 ^ N)) : ℝ :=
  (∑ w951961, ∑ i₂₃, ∑ w081904, ∑ w499664, (t.table 0 (x 0) w951961 w081904 : ℝ) * (t.table 1 (x 1) w951961 w499664 : ℝ) *
    (t.table 2 (x 2) i₂₃ w499664 : ℝ) * (t.table 3 (x 3) i₂₃ w081904 : ℝ)) / 2 ^ t.h

def w746401 (N J : ℕ) (θ acc : ℝ) : Prop :=
  ∃ (t : Fin J → w737099 N) (Z : (Fin 4 → Fin (2 ^ N)) → ℤ), ∀ x,
    |θ * w747749 N x - ∑ j, (t j).v080867 x - Z x| ≤ acc

def w026558 : Prop :=
  ∃ (δ : ℝ) (C : ℕ), 0 < δ ∧ ∃ᶠ N : ℕ in Filter.atTop, ∀ J : ℕ, (J : ℝ) ≤ 2 ^ (δ * N) →
    ¬ w746401 N J (1 / 2 ^ (C * N)) (1 / 2 ^ (2 * C * N))
```

```lean
theorem w423685 : w026558 :=
  Classical.byContradiction fun h => v211985 (v816579.w091369 h) (v816579.w761452 h)
```

[Flat.md](Flat.md) unpacks this proof. The shared table of integers permits a different carry at every input. All four tables and the two exponents belong to each term. No normalization factor other than the dyadic denominator is present.

## Rebuild from the pinned archives

Save the audit directory as `AUDIT` before changing directories. On Linux with elan, Bash, Python 3.9 or later, curl, sha256sum and GNU tar, the following starts with a fresh directory.

```bash
export AUDIT="$PWD"
work=$(mktemp -d)
cd "$work"
bash "$AUDIT/reproduce.sh"
```

The [script](reproduce.sh) runs the finite controls, downloads and checks all 14 [hashes](tarballs.sha256), extracts the archives, compares the source and import tables, prints both blocks and builds the three existence imports with Lean 4.34.1. It checks [the one-bit identity](LastBit.lean), then [Lower.lean](Lower.lean) and [Bound.lean](Bound.lean) at the corresponding build milestones and [Audit.lean](Audit.lean) after the three-root build. Between these steps [FlatCheck.lean](FlatCheck.lean) retains the comparison field of the chosen flat, [HeightsCheck.lean](HeightsCheck.lean) checks the order of quantifiers in the height argument and [ArithmeticCheck.lean](ArithmeticCheck.lean) isolates (A1)–(A6) before replacement. The last file in the run, Audit.lean, adds a stand-alone theorem for the subterm supplied to the consumer in M30189. It also tests definitional preservation of the underlying model, local places and specialization under replacement. Its test and the [proof export replay](Export.md) are separate procedures. The [status](STATUS.md) records both results.

**Local build settings.** The supplied manifest pins Mathlib at `d13f23b723b8a846827a245b89c10fc7d3f11612`. Here git fetch failed, so the nine package trees were unpacked from GitHub codeload tarballs at each manifest revision. An extra Lake JSON file selected those directories, with the original source, manifest and toolchain entries unchanged. For that layout, after placing each package under `.lake/packages/NAME`, run these commands in the project directory.

```bash
python3 - <<'PY'
import json, pathlib
m = json.load(open('lake-manifest.json'))
for p in m['packages']:
    p.update(type='path', dir=str(pathlib.Path('.lake/packages',p['name']).resolve()))
pathlib.Path('local.json').write_text(json.dumps(m))
PY
export LEAN_NUM_THREADS=2
lake --packages=local.json exe cache get
lake --packages=local.json build +P.M32970
lake --packages=local.json env lean "$AUDIT/Lower.lean"
lake --packages=local.json build +P.M91195 +P.M19771 +P.M27339 +P.M27266 +P.M30167 +P.M14770
lake --packages=local.json env lean "$AUDIT/Audit.lean"
```

The old [build log](https://math.mit.edu/~drew/alpoge-anon-claude/release/project-13/logs/build.log) and [axiom output](https://math.mit.edu/~drew/alpoge-anon-claude/release/project-13/logs/axioms.log) are external checks on the full project. MIT's two axiom queries name later theorems. This audit uses the exported subgraph for finer resolution.

### Source check of the lower bound

[Local compilation log](lower-build.log) · [Proof body and axioms](bound.log)

The final build of `+P.M91195` succeeded after 9,265 Lake jobs including cached dependencies. Its local import closure has 342 project modules. The log is cumulative over incremental attempts, including earlier work toward the three roots. There are linter and exponent-evaluation warnings. The warning about an expression exceeding the evaluation threshold concerns simplification, and the file completed successfully. The command `import all P.M91195` in [Bound.lean](Bound.lean) makes the opaque proof body available for printing.

The displayed term uses the two consequences of failure and the incompatibility lemma exactly as in the source. Lean also checked the conclusion after unfolding the quantifiers in `w026558`. All five printed axiom reports, including the expanded check and the three underlying lemmas, contain only `propext`, `Classical.choice` and `Quot.sound`. This confirms the release's formal claim. The independent rank argument in [Flat.md](Flat.md) covers common splits. Its separate bounds for two cuts do not prove the mixed-split result.

### Memory-conscious order for the same build

To avoid loading the private Mathlib environment simultaneously with the modular imports, the local build split project 13 into two passes after the lower bound. With the same package overrides described above, the first pass finishes the modular prerequisites. The second brings in 26 remaining files with older-style imports, including the two final wrappers. No source rewriting is needed. The two commands below can also be run without `--packages=local.json` on a standard checkout.

```bash
LEAN_NUM_THREADS=5 lake --packages=local.json build +P.M29992 +P.M35449 +P.M44660 +P.M51285 +P.M52671 +P.M61107 +P.M65033 +P.M71008
LEAN_NUM_THREADS=1 lake --packages=local.json build +P.M14770 +P.M27266 +P.M30167
LEAN_NUM_THREADS=1 lake --packages=local.json env lean "$AUDIT/Audit.lean"
```

The [modular build log](modules-build.log) ends with 10,377 Lake jobs and covers the pass that brought the cumulative local total to 1,681 project modules.

The local disk budget required removing completed `.setup.json` inputs under the project's `.lake/build/ir` tree after their corresponding Lake traces had been written. They are regenerated as needed. The public [inventory](compiled.tsv) reports hashes of the compiled modules separately from the [source hashes](modules.tsv).

### Source integrity

[The archive comparison](source-identity.txt) checks 3,179 extracted files byte-for-byte, including 3,176 Lean sources and the three configuration files. The count includes `src/Main.lean`, the aggregator. MIT's 3,175-module count concerns the full solution imports. Only the 1,707 modules reachable from the three existence roots are in this audit's import inventory. The check also rejects additional Lean sources under `src`. From the parent of `Arithmetic`, with the tarballs present, run

```bash
python3 "$AUDIT/source_identity.py" | diff -u "$AUDIT/source-identity.txt" -
```

### Result of the three-root build

The [last Lake build](existence-build.log) ended successfully with 10,630 jobs, including reused prerequisites. All 1,707 original project modules in the three-root import union have both an output and a Lake trace. This includes the entire source needed for the numerical Frobenius replacement, even though some declarations in those modules are unused by the proof. The build logs contain warnings, including unused section variables and deprecations. Intermediate attempts were interrupted during memory pressure. The successful run reused completed builds.

The [source inventory](inventory.txt) counted 216,817 lines and found no lexical hits for the listed audit tokens in the import union. A text search is a preliminary check. The per-theorem axiom queries and [separate replay](Export.md) carry the evidence for what the proof actually uses.

The local verification targets existence. The rest of the full release beyond those imports has no local rebuild claim here.


### Isolated source-level proof

The [final run](audit.log) returned exit code zero. It prints the original proof term, the replacement witness, the conditions on the chosen flat, and the separate expanded and original compositions. Each of 30 axiom queries returned exactly the three standard axioms. Both the direct theorem and its expansion are new names in the audit. The proof used by the direct theorem is present in the original source as an argument to a later result.

In the separate [arithmetic log](arithmetic.log), Lean displays `<not imported>` after the full signature of the product-inequality projection. The command prints that projection's statement without its proof body. The construction using the field and its axiom query succeeded. For the field itself see M32461, lines 44–51.

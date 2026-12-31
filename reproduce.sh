#!/usr/bin/env bash
# Run in an empty working directory. Requires bash, curl, GNU tar, sha256sum,
# Python 3, and elan (or the specified Lean and Lake binaries on PATH).
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
data="$here"
if test -e "$here/../evidence/tarballs.sha256"; then data="$here/../evidence"; fi
python3 "$here/compare.py" | diff -u "$here/compare.txt" -
python3 "$here/carry.py" | diff -u "$here/carry.txt" -
python3 "$here/tables.py" | diff -u "$here/tables.txt" -
python3 "$here/support.py" "$data/proof-graph.jsonl.gz" | diff -u "$data/support.tsv" -
python3 "$here/bridges.py" "$data/proof-graph.jsonl.gz" | diff -u "$data/bridges.tsv" -
rev=d4095ece07abc1a29b3b774a14932f72dc158b13
base="https://raw.githubusercontent.com/AndrewVSutherland/alpoge-anon-claude/$rev/original"
test ! -e Arithmetic || { echo "Please use an empty directory" >&2; exit 1; }
while read -r hash tarfile; do
    curl -fLsS --retry 3 "$base/$tarfile" -o "$tarfile"
done < "$data/tarballs.sha256"
sha256sum -c "$data/tarballs.sha256"
for file in Arithmetic_part*of14.tar.gz; do tar -xzf "$file"; done
python3 "$here/source_identity.py" | diff -u "$data/source-identity.txt" -
cd Arithmetic/project-13
python3 "$here/inventory.py" reproduced | tee reproduced.txt
diff -u "$data/modules.tsv" reproduced/modules.tsv
diff -u "$data/imports.tsv" reproduced/imports.tsv
sed -n '11,30p' src/P/M32970.lean
sed -n '10,11p' src/P/M91195.lean
cat lean-toolchain
lean --version | tee version.txt
grep -F 'version 4.34.1' version.txt
lean "$here/LastBit.lean" | diff -u "$data/bit.log" -
lake exe cache get
lake build +P.M32970
lake env lean "$here/Lower.lean" | tee lower.log
lake build +P.M91195
lake env lean "$here/Bound.lean" | tee bound.log
lake build +P.M19771
lake env lean "$here/FlatCheck.lean" | tee flat.log
lake build +P.M27339
lake env lean "$here/HeightsCheck.lean" | tee heights.log
lake build +P.M27266
lake env lean "$here/ArithmeticCheck.lean" | tee arithmetic.log
lake build +P.M14770 +P.M27266 +P.M30167 2>&1 | tee existence-build.log
lake env lean "$here/Audit.lean" | tee existence.log
# Fail if any printed axiom list contains unexpected declarations.
python3 - <<'PY'
import re
from pathlib import Path
for log, target in [('lower.log','zero_phase_exponent'),('bound.log','exact_lower_bound'),('flat.log','family'),('heights.log','simultaneous_heights'),('arithmetic.log','arithmetic_alone'),('existence.log','exists_original')]:
    s=Path(log).read_text()
    rows=re.findall(r"'([^']+)' depends on axioms:\s*\[([^\]]*)\]",s)
    allowed={'propext','Classical.choice','Quot.sound'}
    for name,axes in rows:
        assert set(axes.split(', '))<=allowed, (name,axes)
    if target=='exists_original':
        assert any(n.endswith('.'+target) and set(a.split(', '))==allowed for n,a in rows)
    else:
        assert target in s
    print(log,'checked',len(rows),'nonempty axiom lists')
PY

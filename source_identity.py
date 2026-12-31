"""Run in directory holding all 14 pinned tarballs and Arithmetic/project-13."""
import hashlib,tarfile
from pathlib import Path
here=Path(__file__).resolve().parent
data=here if (here/'modules.tsv').exists() else here.parent/'evidence'
manifest=(data/'tarballs.sha256').read_text().splitlines()
assert len(manifest)==14
start='Arithmetic/project-13/'
seen=set()
def digest(f):return hashlib.sha256(f.read_bytes()).hexdigest()
for line in manifest:
    h,a=line.split()
    assert h==digest(Path(a)),a
    with tarfile.open(a,'r:gz') as t:
        for member in t:
            if not member.isfile() or not member.name.startswith(start):continue
            name=member.name
            assert name not in seen and '..' not in Path(name).parts
            seen.add(name)
            assert hashlib.sha256(t.extractfile(member).read()).hexdigest()==digest(Path(name)),name
names=list(Path(start+'src').rglob('*.lean'))
assert all(str(x) in seen for x in names)
assert all(start+x in seen for x in ('lakefile.toml','lake-manifest.json','lean-toolchain'))
for row in (data/'modules.tsv').read_text().splitlines()[1:]:
    mod,sha,lines=row.split()
    name=start+'src/'+mod.replace('.','/')+'.lean'
    assert name in seen and digest(Path(name))==sha
print('Archive hashes verified:',len(manifest))
print('Exact project-13 files matched:',len(seen))
print('Lean source files with no additional .lean files in src:',len(names))
print('All module hashes in the existence inventory matched.')

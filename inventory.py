"""Run from project-13. The output is a module import graph, not proof dependency data."""
from pathlib import Path
import re, hashlib, sys, csv
out=Path(sys.argv[1])
out.mkdir(exist_ok=True,parents=True)
sources={'.'.join(f.relative_to('src').with_suffix('').parts):f for f in Path('src').rglob('*.lean')}
adj={m:re.findall(r'^(?:public\s+)?import\s+(?:all\s+)?([\w.]+)',p.read_text(),re.M) for m,p in sources.items()}
def closure(roots):
    seen=set()
    todo=list(roots)
    while todo:
        m=todo.pop()
        if m in seen: continue
        if m not in adj:
            assert not m.startswith(('P.','Q.','Statements.')),m
            continue
        seen.add(m)
        todo.extend(adj[m])
    return seen
roots=['P.M14770','P.M27266','P.M30167']
need=closure(roots)
pattern=r'\b(?:axiom|sorry|admit|native_decide|unsafe|implemented_by|run_cmd|run_tac|initialize|elab)\b|#(?:eval|exit)\b|@\[extern'
hits=[]
with (out/'modules.tsv').open('w') as f,(out/'imports.tsv').open('w') as g:
    print('module','sha256','lines',sep='\t',file=f)
    print('consumer','import',sep='\t',file=g)
    for m in sorted(need):
        b=sources[m].read_bytes()
        print(m,hashlib.sha256(b).hexdigest(),len(b.splitlines()),sep='\t',file=f)
        for n in adj[m]: print(m,n,sep='\t',file=g)
        for i,l in enumerate(b.decode().splitlines(),1):
            if re.search(pattern,l): hits.append((m,i,l))
print('Local modules in the three-root union:',len(need))
print('Lines (splitlines):',sum(len(sources[m].read_bytes().splitlines()) for m in need))
print('Import edges including direct external imports:',sum(len(adj[m]) for m in need))
for m in ['P.M32970','P.M91195','P.M84683','P.M16933','P.M59042','P.M19771','P.M27339']+roots:
    S=closure([m])
    print(m,len(S),'modules including root. M11587 present:', 'P.M11587' in S)
print('Lexical hits for audit pattern:',len(hits))
for h in hits: print(h)
print('Files mentioning w951689:',sum('w951689' in f.read_text() for f in sources.values()))
assert not any(m in need for m in ['P.M30189','P.M70586'])

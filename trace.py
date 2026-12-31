"""Read the delivered gzip graph. Show shortest prerequisite path or audited closure.
Examples: python3 trace.py w148654 w423685
          python3 trace.py w994856 w646672
          python3 trace.py w487609
"""
from collections import deque
from pathlib import Path
import gzip,json,sys
from array import array
here=Path(__file__).resolve().parent
where=here/'proof-graph.jsonl.gz'
if not where.exists():where=here.parent/'evidence'/'proof-graph.jsonl.gz'
deps={}
names={}
idx={}
axioms=set()
with gzip.open(where,'rb') as g:
    for line in g:
        i,kind,ns,t,v=json.loads(line)
        assert all(x in deps for x in t+v)
        deps[i]=(array('I',t),array('I',v))
        names[i]=ns[0]
        for n in ns:
            assert n not in idx
            idx[n]=i
        if kind=='axiom': axioms.add(i)
def resolve(key):
    if key in idx:return idx[key]
    matches=[s for s in idx if s.endswith('.'+key)]
    if len(matches)!=1:
        raise SystemExit(f'{key}: {len(matches)} matches. Use qualified names. '+', '.join(matches[:8]))
    return idx[matches[0]]
if len(sys.argv) not in (2,3):
    raise SystemExit('usage: python3 trace.py CONSUMER [PREREQUISITE]')
u=resolve(sys.argv[1])
goal=resolve(sys.argv[2]) if len(sys.argv)==3 else None
seen={u:None}
todo=deque([u])
while todo:
    i=todo.popleft()
    if i==goal:break
    for group in deps[i]:
        for d in group:
            if d not in seen:
                seen[d]=i
                todo.append(d)
if goal is None:
    print(names[u],len(seen),'blocks. Axioms:',', '.join(sorted(names[k] for k in axioms & seen.keys())))
elif goal not in seen:
    print('No block path from',names[u],'to',names[goal])
else:
    p=[goal]
    while p[-1]!=u:p.append(seen[p[-1]])
    print(names[u], 'block',u)
    for a,b in zip(p[:0:-1],p[-2::-1]):
        how='/'.join(t for t,g in zip(('type','value'),deps[a]) if b in g)
        print('  via',how,'->',names[b],'block',b)

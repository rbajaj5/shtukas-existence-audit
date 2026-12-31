"""Classify names reachable from named milestones in the delivered Lean export.
Requires Python 3.9+ with assertions enabled. No third-party dependencies.
"""
import gzip, json, sys
from array import array
from collections import Counter
from pathlib import Path

def pairs(rows):
    for row in rows.splitlines():
        if not row.strip(): continue
        start, *ends = row.split()
        for end in ends: yield start, end

positive = list(pairs("""
w026558 w746401
w746401 w737099.v080867 w747749
w423685 w026558 w091369 w761452 v211985
w091369 w499401 w219943.w284285
w761452 w159696 w219943.w284285
v211985 w400053 v810778.v205952 v810778.v523691 w341364 w415100
w481863 w404808 w026558 v233276
w026558.w549186 w481863 w284285 w303269.w549186
w303269.w549186 w873584 v951689 w474805 w131036
w131036 w103917 w357961.w814154 w296995
w873584 w303269 v233276
w148654 w423685 w026558.w549186 v174784.v452872
v174784.v452872 w786512 w666273
w666273 w994856 w988133
w786512 w190916.w385255
w994856 w101044 w872582 w903411 w551661 w017852 w053218
w101044 w883009 w646672
w190916.w385255 Flat.w385255
w646672 Flat.w385255
w811547 w879574 w347637 w457598 w912216 w606551
w457598 w425382 w887255.v153612
w912216 w211254
w606551 w554418 w391324 w909562 w826864
w826864 w683437 w332460
w487609 w963912 w905805 w391135
w963912 w347031
w391135 w928681
w905805 w656312
w656312 w928681
w928681 w074383 w488772 w977193
w074383 w455497 w332460 BaseChange.w677320
w332460 w078251 w581068 w793853
"""))
negative = list(pairs("""
w423685 w481863 w873584 w303269.w549186 w844658
w481863 w423685 w844658
w284285 w423685 w844658
w026558.w549186 w423685 w844658
w303269.w549186 w423685 w844658
v174784.v452872 w423685 w026558.w549186
w786512 w646672
w994856 w190916.w385255
w811547 w148654 w423685 v174784.v452872 w844658
w487609 w811547 w148654 w423685 w844658
"""))
keys = sorted({x for pair in positive+negative for x in pair})
bits = {x: 1 << i for i,x in enumerate(keys)}
suffixes = {s.rsplit('.',1)[-1] for s in keys}
by_name, by_id, all_paths, value_paths = {}, {}, {}, {}
counts = {}
roots = ['w148654','w811547','w487609']
graph_path = Path(sys.argv[1])
with gzip.open(graph_path,'rb') as graph:
    for line in graph:
        block,kind,names,t,v = json.loads(line)
        seed = 0
        for name in names:
            if name.rsplit('.',1)[-1] not in suffixes: continue
            for key in keys:
                if name==key or name.endswith('.'+key):
                    assert key not in by_name,(name,by_name.get(key))
                    by_name[key]=name
                    by_id[key]=block
                    seed |= bits[key]
        a=b=seed
        for i in t:a |= all_paths[i]
        for i in v:
            a |= all_paths[i]
            b |= value_paths[i]
        assert block not in all_paths
        all_paths[block],value_paths[block] = a,b
        counts[block] = array("I",set(t+v))
assert set(keys)==set(by_name),set(keys)-set(by_name)
assert len(counts)==95439 and sum(map(len,counts.values()))==3163518
# The three original roots together must exhaust exactly the delivered graph.
membership={by_id[r]:1<<i for i,r in enumerate(roots)}
for b in reversed(counts):
    assert b in membership,b
    for c in counts[b]: membership[c]=membership.get(c,0)|membership[b]
for k,n in sorted(Counter(membership.values()).items()):
    print('+'.join(r for i,r in enumerate(roots) if k&(1<<i)),n,'blocks', file=sys.stderr)
print('consumer','prerequisite','reachability',sep='\t')
bad=[]
for expected,items in [(True,positive),(False,negative)]:
    for lhs,rhs in items:
        i=by_id[lhs]
        reached=bool(all_paths[i]&bits[rhs])
        value=bool(value_paths[i]&bits[rhs])
        assert not value or reached
        if reached!=expected: bad.append((lhs,rhs,reached))
        print(by_name[lhs],by_name[rhs],'value' if value else ('with_type' if reached else 'absent'),sep='\t')
assert not bad,bad
print(len(positive),'positive and',len(negative),'negative reachability checks passed',file=sys.stderr)

"""Use graph.raw and names.json from export_graph.py. Each inductive family is one block."""
from pathlib import Path
from collections import deque
import orjson as j, re,sys,gzip
from array import array
from hashlib import sha256
names=j.loads(Path('names.json').read_bytes())
a='w357961.'
b='w439130.w906888.'
c=a+'v174784.'
top=['w439130.G.w148654',a+'w811547',b+'w487609']
watch=[a+x for x in ('w746401','w026558','v816579.w091369','v816579.w761452','v810778.v211985','v810778.w423685','w026558.w481863','w219943.w284285','w873584','Flat.v951689','w303269.w549186','w026558.w549186','w039973','w016441')]+[c+x for x in ('w495053.w646672','w786512','w994856','w666273','v452872')]+[top[0],a+'w811547',a+'v746865',a+'w322504.w332460']+[b+x for x in ('w455497','w074383','w928681')]+[a+'v746865.w905805']+[b+x for x in ('w347031','w391135','w487609','v992012.w282740')]
wanted=set(watch)
idx={s:i for i,s in enumerate(names) if s in wanted}
assert set(idx)==wanted,wanted-set(idx)
ID=array('i',[-1])*len(names)
records=Path('graph.raw').read_bytes().splitlines()
axioms=[]
for k,line in enumerate(records):
    ids,kind,t,v,roots=j.loads(line)
    for i in ids:
        assert ID[i]<0
        ID[i]=k
    if kind=='axiom':axioms.append(names[ids[0]])
assert sorted(axioms)==['Classical.choice','Quot.sound','propext'],axioms
graph=[]
for k,line in enumerate(records):
    ids,kind,t,v,roots=j.loads(line)
    dep={ID[i] for i in t+v}-{k}
    assert all(0<=x<k for x in dep),(names[ids[0]],dep)
    graph.append(array('i',sorted(dep)))
def close(xs):
    stack=[ID[idx[x]] for x in xs]
    seen=set()
    while stack:
        i=stack.pop()
        if i not in seen:
            seen.add(i)
            stack.extend(graph[i])
    return seen
def path(x,y):
    f=ID[idx[x]]
    parent={f:None}
    q=deque([f])
    z=ID[idx[y]]
    while q:
        i=q.popleft()
        if i==z:
            ans=[]
            while i!=None:
                ans.append(names[j.loads(records[i])[0][0]])
                i=parent[i]
            return ans[::-1]
        for h in graph[i]:
            if h not in parent: parent[h]=i; q.append(h)
    return []
union=close(top)
print('Existence roots',top)
print('Blocks including Mathlib',len(union),'edges',sum(len(graph[m]) for m in union))
print('In the enclosing export',len(graph),'blocks. Axioms',axioms)
print('Numeric closure data use each mutually inductive family as one block.')
with open('reach.tsv','w') as f:
    print('constant','in_existence','blocks','axioms','reaches_support_identity',sep='\t',file=f)
    for x in watch:
        s=close([x])
        print(x,ID[idx[x]] in union,len(s),','.join(z for z in sorted(axioms) if ID[names.index(z)] in s),ID[idx[c+'w495053.w646672']] in s,sep='\t',file=f)
with open('paths.txt','w') as f:
    for x,y in [(watch[5],watch[i]) for i in (2,3,4)]+[(watch[11],watch[i]) for i in (6,7,10)]+[(watch[10],watch[9])]+[(top[0],watch[i]) for i in (5,11,18)]+[(watch[18],watch[i]) for i in (15,17)]+[(watch[17],watch[16]),(watch[16],watch[14]),(top[2],b+'w391135'),(top[2],a+'v746865.w905805'),(b+'w391135',b+'w928681'),(b+'w928681',b+'w074383'),(b+'w074383',b+'w455497')]+[(watch[-1],x) for x in top]:
        p=path(x,y)
        assert p,(x,y)
        print(' -> '.join(p),file=f)
    assert not path(watch[11],watch[14]) and not path(watch[5],watch[14])
    assert ID[idx[watch[-1]]] not in union
with gzip.GzipFile('proof-graph.jsonl.gz','wb',mtime=0) as f,open('keep.txt','w') as keep:
    for k in sorted(union):
        ids,kind,t,v,roots=j.loads(records[k])
        print(k,file=keep)
        f.write(j.dumps([k,kind,[names[x] for x in ids],sorted({ID[x] for x in t}-{k}),sorted({ID[x] for x in v}-{k})])+b'\n')
print('All dependency assertions passed.')

"""Locate the literal type and proof subtrees in the pinned export_graph output."""
import orjson as j, mmap
from pathlib import Path
names=j.loads(Path('names.json').read_bytes())
f=open('expr.bin','rb')
E=memoryview(mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ)).cast('i')
n=len(E)//3
def child(i):
    return list(E[3*i:3*i+3])
def trees(k):
    if k < 0:
        return names[-k]
    return [k,*[trees(i) for i in child(k) if i<n]]
def collect(root):
    seen=set()
    stack=[root]
    while stack:
        i=stack.pop()
        if i in seen: continue
        seen.add(i)
        stack.extend(v for v in child(i) if 0<=v<n)
    return seen
def consts(root):
    return {names[-i] for u in collect(root) for i in child(u) if i<0}
ns='w439130.w906888.'
want={ns+'w963912',ns+'v992012.w282740'}
roots={}
for i,l in enumerate(open('graph.raw','rb')):
    ids,kind,_,_,e=j.loads(l)
    name=names[ids[0]]
    if name in want:
        roots[name]=e[-1]
        print(i,name,kind,e)
ty=child(roots[ns+'w963912'])[1]
val,=[u for u in collect(roots[ns+'v992012.w282740']) if
      0<=child(u)[0]<n and child(child(u)[0])[0]<0 and
      names[-child(child(u)[0])[0]]==ns+'w487609']
assert ty==20725347 and val==45192955
assert consts(ty)=={'Exists','w357961.v746865',ns+'w347031'}
assert consts(val)=={'Nonempty.elim','Nonempty','w357961.v827334','w357961.v746865',
                     'w439130.G.w148654','w357961.w811547',ns+'w487609'}
print('Type',trees(ty))
print('Value',trees(val))

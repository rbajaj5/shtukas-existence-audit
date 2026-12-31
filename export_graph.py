"""Decode the pinned lean4export 3.1.0 export via stdin. Treat each inductive family as a block.
Uses orjson for speed. This reads references, not proof validity.
"""
from array import array
import hashlib,sys,orjson as j
from collections import Counter
from pathlib import Path
digest=hashlib.sha256()
names=['']
# Negative children encode names and nonnegative children encode expressions.
E=array('i')
empty=2**31-1
counts=Counter()
def refs(roots):
    out=set()
    seen=set()
    stack=roots[:]
    while stack:
        i=stack.pop()
        if i<0:
            out.add(-i)
        elif i!=empty and i not in seen:
            seen.add(i)
            k=i*3
            stack.append(E[k])
            if E[k+1]!=empty:
                stack.append(E[k+1])
                if E[k+2]!=empty: stack.append(E[k+2])
    return sorted(out)

def scan():
    fout=open('graph.raw','wb')
    for line in sys.stdin.buffer:
        digest.update(line)
        d=j.loads(line)
        if 'ie' in d:
            assert d['ie']*3==len(E)
            if 'app' in d:
                a=d['app']
                E.extend((a['fn'],a['arg'],empty))
            elif 'const' in d:
                E.extend((-d['const']['name'],empty,empty))
            elif 'proj' in d:
                a=d['proj']
                E.extend((a['struct'],-a['typeName'],empty))
            elif 'forallE' in d or 'lam' in d or 'letE' in d:
                a=d.get('forallE') or d.get('lam') or d['letE']
                E.extend((a['type'],a['body'],a.get('value',empty)))
            else:
                assert any(k in d for k in ('sort','bvar','natVal','strVal')),d
                E.extend((empty,empty,empty))
        elif 'in' in d:
            assert d['in']==len(names)
            a=d.get('str') or d['num']
            pre=names[a['pre']]
            last=a['str'] if 'str' in a else str(a['i'])
            names.append((pre+'.' if pre else '')+last)
        elif 'il' in d: continue
        elif 'meta' in d:
            assert d['meta']['format']['version']=='3.1.0'
            print(d,flush=True)
        else:
            (kind,a),=d.items()
            counts[kind]+=1
            if kind=='inductive':
                parts=a['types']+a['ctors']+a['recs']
                vals=[r['rhs'] for rec in a['recs'] for r in rec['rules']]
            else:
                assert kind in ('axiom','thm','def','quot','opaque'),kind
                parts=[a]
                vals=[a['value']] if 'value' in a else []
            ids=[p['name'] for p in parts]
            types=[p['type'] for p in parts]
            fout.write(j.dumps([ids,kind,refs(types),refs(vals),types+vals])+b'\n')
    fout.close()
    print('names',len(names),'expressions',len(E)//3,'blocks',counts,flush=True)
    print('SHA-256',digest.hexdigest(),flush=True)
    assert digest.hexdigest()=='c9fc3e0c19eb3a9f962b886ef748be8f2022da2add65e78586f05ce7839048a3'
    Path('names.json').write_bytes(j.dumps(names))
    with open('expr.bin','wb') as f:E.tofile(f)
if __name__=='__main__': scan()

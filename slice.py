"""Read the same export on stdin after export_graph.py and closure.py.
Emit an export with just the three-root union. Keep names and universes unchanged.
Expression numbers are dense, so renumber expression references in source order.
"""
from array import array
from pathlib import Path
import sys, orjson as j, hashlib
def main():
    keep={int(i) for i in open('keep.txt')}
    E=array('i')
    with open('expr.bin','rb') as f: E.fromfile(f,Path('expr.bin').stat().st_size//E.itemsize)
    n=len(E)//3
    used=bytearray(n)
    for k,line in enumerate(open('graph.raw','rb')):
        if k in keep:
            for i in j.loads(line)[-1]:used[i]=1
    compose = '--compose' in sys.argv
    if compose:
        # In this pinned export, take the consequent of w963912 and the argument
        # supplied to w014521 in w282740. No changes to either expression.
        ty,val=20725347,45192955
        assert E[3*20729586+1]==ty
        used[ty]=used[val]=1
    for i in reversed(range(n)):
        if used[i]:
            for r in E[3*i:3*i+3]:
                if 0<=r<n:
                    assert r<i
                    used[r]=1
    del E
    print('Retained expressions',sum(used),'of',n,file=sys.stderr,flush=True)
    ren=array('I',[0])*n
    k=ei=di=ni=0
    def remap(x,keys):
        for field in keys:
            i=x[field]
            assert used[i] and i<ei
            x[field]=ren[i]
    write=sys.stdout.buffer.write
    digest=hashlib.sha256()
    for line in sys.stdin.buffer:
        digest.update(line)
        d=j.loads(line)
        if 'ie' in d:
            i=d['ie']
            if not used[i]:continue
            ei=i
            d['ie']=ren[i]=k
            k+=1
            if 'app' in d:remap(d['app'],('fn','arg'))
            if 'lam' in d:remap(d['lam'],('body','type'))
            if 'proj' in d:remap(d['proj'],('struct',))
            if 'letE' in d:remap(d['letE'],('type','value','body'))
            if 'forallE' in d:remap(d['forallE'],('type','body'))
        elif 'in' in d or 'il' in d or 'meta' in d:
            if 'in' in d:ni=d['in']
            write(line)
            continue
        else:
            di+=1
            if di-1 not in keep:continue
            ei=n
            (kind,a),=d.items()
            if kind=='inductive':
                for part in a['types']+a['ctors']+a['recs']:remap(part,('type',))
                for rec in a['recs']:
                    for rule in rec['rules']:remap(rule,('rhs',))
            else:
                remap(a,('type',))
                if 'value' in a:remap(a,('value',))
        write(j.dumps(d)+b'\n')
    assert k==sum(used) and di==165047
    assert digest.hexdigest()=='c9fc3e0c19eb3a9f962b886ef748be8f2022da2add65e78586f05ce7839048a3'
    if compose:
        assert ni==1230484
        ni+=1
        write(j.dumps({'in':ni,'str':{'pre':0,'str':'AuditNumericalExistence'}})+b'\n')
        write(j.dumps({'thm':{'all':[ni],'levelParams':[],'name':ni,'type':ren[ty],'value':ren[val]}})+b'\n')
        print('Appended theorem. Remapped type and value',ren[ty],ren[val],file=sys.stderr)
if __name__=='__main__':main()

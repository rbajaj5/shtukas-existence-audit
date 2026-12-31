"""Reachability checks against the delivered graph alone, using dependency-first order."""
import gzip,json,sys
probes=['w357961.Flat.w844658','w357961.Flat.w385255','w357961.v174784.w495053.w646672','w357961.v174784.w190916.w385255']
watch=['w357961.'+s for s in ['v810778.w423685','w026558.w481863','w219943.w284285','Flat.v951689','w303269.w549186','w026558.w549186','v174784.w786512','v174784.w101044','v174784.w994856','v174784.v452872','w811547']]+['w439130.G.w148654','w439130.w906888.w487609']
masks={}
seen={}
with gzip.open(sys.argv[1],'rb') as g:
    for row in g:
        block,kind,names,t,v=json.loads(row)
        bits=0
        for i,name in enumerate(probes):
            if name in names:bits|=1<<i
        for dep in t+v: bits|=masks[dep]
        masks[block]=bits
        for name in names:
            if name in watch or name in probes:seen[name]=bits
print('consumer',*probes,sep='\t')
for n in probes+watch:
    print(n,*[int(bool(seen[n]&(1<<i))) for i in range(4)],sep='\t')
assert len(masks)==95439

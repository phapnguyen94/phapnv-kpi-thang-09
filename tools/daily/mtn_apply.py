import sys,json,collections,copy;sys.path.insert(0,'/tmp/w')
from mtn_build import *
P='/home/claude/phapnv-kpi-thang-09/index.html'
def vg(rows):
    xs=set();vs=set()
    for r in rows:
        if r[37]!='N':continue
        okq=f(r[28])>=4 or f(r[27])>=1
        if r[21]=='Coffee' and okq:xs.add(str(r[16]))
        if r[23] in('08TR00038','08TR00055') and okq:vs.add(str(r[16]))
    return len(vs),len(xs)
days=['%02d'%d for d in range(1,23)]
byrd=collections.defaultdict(list)
for r in dt:
    if str(r[13])[3:5]=='12':byrd[(r[3],str(r[13])[:2])].append(r)
def run(M,write=False):
    chk=collections.Counter()
    for rp in M['reps']:
        for d in days:
            rows=byrd.get((rp['name'],d),[])
            v=sum(f(r[32]) for r in rows if r[37]=='N')
            if d=='17' and not write and rp['day'].get('17',0)>0:
                m=mix(rows);o=rp['mix']['17'];tv,tx=vg(rows)
                chk['tv']+=tv==o['tv'];chk['tx']+=tx==o['tx'];chk['n']+=1
            if write:
                if v>0 or d in rp['day']:rp['day'][d]=v
                if rows:
                    m=mix(rows);m['tv'],m['tx']=vg(rows);rp['mix'][d]=m
        if write:rp['th']=sum(rp['day'].values())
    return chk
if __name__=='__main__':print(run(M))

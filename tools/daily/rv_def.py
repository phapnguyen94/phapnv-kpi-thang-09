import sys,json,collections,pickle;sys.path.insert(0,'/tmp/w')
from fund2 import dt,f
S=pickle.load(open('/tmp/w/S79.pkl','rb'));K=S['k9']['KPI THÁNG']
s=open('/home/claude/phapnv-kpi-thang-09/index.html',encoding='utf8').read();dec=json.JSONDecoder()
T=dec.raw_decode(s[s.index('window.T12_DATA=')+16:])[0]
cust={c['c']:c for c in T['cust']}
blk={str(r[1]).strip():r for r in K[5:] if r[1]}
def dayrows(d):return [r for r in dt if str(r[13])[3:5]=='12' and str(r[13])[:2]==d and r[37]=='N']
firstd={}
for r in dt:
    if str(r[13])[3:5]=='12' and r[37]=='N':
        k=str(r[16]);d=str(r[13])[:2]
        if k not in firstd or d<firstd[k]:firstd[k]=d
def metrics(rows,d,types=None):
    out=collections.defaultdict(lambda:collections.defaultdict(set));lines=collections.Counter();ml=collections.Counter()
    for r in rows:
        rep=r[3];k=str(r[16]);ch=r[39]
        if ch=='Kênh Off Premise':out[rep]['pcoff'].add(k)
        if ch=='Kênh On Premise':out[rep]['pcon'].add(k)
        if r[21]=='Processed Meats':
            out[rep]['pcmeat'].add(k);ml[rep]+=1
        elif r[21]!='Beer':
            out[rep]['pcx'].add(k);lines[rep]+=1
        okq=f(r[28])>=4 or f(r[27])>=1
        if r[21]=='Coffee' and okq:out[rep]['xanh'].add(k)
        if r[23] in('08TR00038','08TR00055') and okq:out[rep]['vang'].add(k)
        if firstd.get(k)==d:out[rep]['new'].add(k)
        if 'Búp Non' in str(r[22]):out[rep]['tea'].add(k)
    return out,lines,ml
if __name__=='__main__':
    out,lines,ml=metrics(dayrows('17'),'17')
    names=[r['name'] for r in T['reps'] if 'Pháp' in r['team']]
    code={r['name']:r['code'] for r in T['reps']}
    res=collections.Counter()
    for n in names:
        b=blk[code[n]];o=out[n]
        pcx=len(o['pcx']);lp=lines[n]/pcx if pcx else 0;lm=ml[n]/len(o['pcmeat']) if o['pcmeat'] else 0
        cmp={'new':(len(o['new']),b[228]),'pcoff':(len(o['pcoff']),b[229]),'pcon':(len(o['pcon']),b[230]),'pcx':(pcx,b[231]),'line':(lines[n],b[232]),'lppc':(lp,b[233]),'lppcm':(lm,b[234]),'xanh':(len(o['xanh']),b[235]),'vang':(len(o['vang']),b[236]),'tea':(len(o['tea']),b[237])}
        for k,(a,c) in cmp.items():res[k]+=abs(float(a)-float(c or 0))<1e-6
    print(res,len(names))

import sys,json,collections;sys.path.insert(0,'/tmp/w')
from fund2 import dt,f
s=open('/home/claude/phapnv-kpi-thang-09/index.html',encoding='utf8').read();dec=json.JSONDecoder()
T=dec.raw_decode(s[s.index('window.T12_DATA=')+16:])[0];M=T['mtn']
def brand(g,ng):
    g=str(g)
    if 'Story' in g:return 'Chinsu Story'
    if 'Lemona' in g:return 'Compact'
    if 'Vivant' in g or 'Vĩnh Hảo' in g:return 'Vivant'
    if "B'fast" in g:return "B'fast"
    if 'Red Ruby' in g:return 'Red Ruby'
    if 'Omachi' in g:return 'Omachi'
    if 'Kokomi' in g or 'Komi' in g:return 'Kokomi'
    if 'Vinacafé' in g:return 'Vinacafe'
    if 'Wake Up' in g:return 'Wake up'
    if 'Wake up 247' in g:return 'Wake up 247'
    if 'Búp Non' in g:return 'Bupnon TEA365'
    if 'Nam Ngư' in g:return 'Nam Ngư'
    if 'Tam Thái' in g:return 'Tam Thái Tử'
    if 'Chinsu' in g or 'CHIN' in g.upper():return 'Chinsu'
    if 'Chanté' in g:return 'Chanté'
    if 'Homey' in g:return 'Homey'
    if 'Joins' in g:return 'Joins'
    if 'NET' in g:return 'NET'
    if 'Ponnie' in g:return 'Ponnie'
    if 'Cao Bồi' in g or 'cao bồi' in g:return 'Heo Cao Bồi'
    if ng in('Seasoning',):return 'Chinsu'
    return g or None
def mix(rows):
    ng=collections.defaultdict(float);nh=collections.defaultdict(float);od=set();odx=set();kh=set();on=set()
    for r in rows:
        v=f(r[32])
        if r[37]=='N':
            ng[r[21]]+=v;b=brand(r[22],r[21]);nh[b]+=v
        od.add(r[6])
        if r[21]!='Processed Meats':odx.add(r[6])
        kh.add(str(r[16]))
        if r[39]=='Kênh On Premise':on.add(str(r[16]))
    return {'ng':dict(ng),'nh':dict(nh),'ord':len(od),'ordx':len(odx),'ln':sum(1 for r in rows if r[37]=='N' and r[21]!='Processed Meats'),'pc':len(kh),'pon':len(on)}
if __name__=='__main__':
    P=[r for r in M['reps'] if r['day'].get('17',0)>0]
    ok=collections.Counter();tot=0
    for rp in P:
        rows=[r for r in dt if r[3]==rp['name'] and str(r[13])[:5]=='17/12']
        m=mix(rows);o=rp['mix']['17'];tot+=1
        for k in('ord','ordx','ln','pc','pon'):ok[k]+=m[k]==o[k]
        ok['ng']+=all(abs(m['ng'].get(a,0)-b)<1 for a,b in o['ng'].items())
        bad=[(a,b,m['nh'].get(a)) for a,b in o['nh'].items() if abs((m['nh'].get(a) or 0)-b)>1]
        ok['nh']+=not bad
        if bad and tot<3:print(rp['name'],bad[:4])
    print(ok,tot)

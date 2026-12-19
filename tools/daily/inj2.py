import json,re,collections,sys
sys.path.insert(0,'/tmp/w')
from fund2 import *
p='/home/claude/phapnv-kpi-thang-09/index.html'
s=open(p,encoding='utf8').read();dec=json.JSONDecoder()
k='window.T12_DATA=';i=s.index(k)+len(k);T,e=dec.raw_decode(s[i:])
UP='18'
by=collections.defaultdict(list)
for r in dt:
    if r[3]!='' and sel(r,UP):by[r[3]].append(r)
for o in T['fund']:
    rs=by.get(o['name'],[])
    o['all']=met(rs)
    o['xm']=met([r for r in rs if r[21]!='Processed Meats'])
    o['off']=met([r for r in rs if r[39]=='Kênh Off Premise' and r[21]!='Processed Meats'])
    o['offa']=met([r for r in rs if r[39]=='Kênh Off Premise'])
    o['offall']=dict(o['offa'])
    o['on']=met([r for r in rs if r[39]=='Kênh On Premise'])
    for g in list(o['ng']):
        m=met([r for r in rs if r[21]==g]);o['ng'][g]={'kh':m['pc'],'lines':m['lines'],'orders':m['orders'],'ds':m['ds']}
# fx
D='18/12'
allrows=collections.defaultdict(list)
for r in dt:
    if r[3]!='' and str(r[13])[:5]==D:allrows[r[3]].append(r)
fxd=T['fx'];
if D not in fxd['dates']:fxd['dates'].append(D)
q=lambda r:f(r[28])>=4 or f(r[27])>=1
cum=collections.defaultdict(list)
for r in dt:
    if r[3]!='' and sel(r,UP):cum[r[3]].append(r)
for x in fxd['reps']:
    rs=allrows.get(x['name'],[])
    cb=len({r[6] for r in rs if r[37]=='Y' and r[23] in('03OT00547','08TL001')})
    tea=[r for r in rs if r[22]=='Trà Búp Non Tea 365']
    x['days'][D]=[len({r[6] for r in rs}),0,cb,len({r[6] for r in tea if r[39]=='Kênh On Premise'}),len({r[6] for r in tea if r[39]=='Kênh Off Premise'}),
      len({r[16] for r in rs if r[21]=='Coffee' and q(r)}),len({r[16] for r in rs if r[23] in('08TR00038','08TR00055') and q(r)})]
    c=cum[x['name']]
    if 'kv' not in x: continue
    x['kv']['tx'][1]=float(len({r[16] for r in c if r[21]=='Coffee'}));x['kv']['tv'][1]=float(len({r[16] for r in c if r[23] in('08TR00038','08TR00055')}))
    z=T['xz'].get(x['name'])
    if z:z[1]=x['kv']['tx'][1];z[2]=z[0]-z[1] if False else z[0]-z[1];z[3]=z[1]/z[0] if z[0] else 0
print(sum(x['days'][D][0] for x in fxd['reps']),fxd['dates'][-3:])
s=s[:i]+json.dumps(T,ensure_ascii=False,separators=(',',':'))+s[i+e:]
m=re.search(r'var B="(\d+)"',s);nb=str(int(m.group(1))+1);s=s.replace(m.group(0),'var B="%s"'%nb)
open(p,'w',encoding='utf8').write(s);open('/home/claude/phapnv-kpi-thang-09/version.json','w').write(json.dumps({"build":nb}));print(nb)

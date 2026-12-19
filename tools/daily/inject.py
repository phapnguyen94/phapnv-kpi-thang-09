import json,pickle,re,sys
sys.path.insert(0,'/tmp/w')
from l1 import build_l1
from l2 import build_l2
from bn import build_bn
S=pickle.load(open('/tmp/w/S79.pkl','rb'));O=json.load(open('/tmp/w/old_T12.json'));D=json.load(open('/tmp/w/old_D12.json'));B=json.load(open('/tmp/w/old_BN12.json'))
UPD,EL='18/12',16
N=build_l1(S['k9'],O,UPD,EL)
for h,o in zip(N['hv'],O['hv']):
    if o.get('cap') is None:h['cap']=None
ND,_,_,_=build_l2(S['k9'],D,UPD,EL,S['k9']['DT Onetech'][4:],S['k7'])
tot=sum(x['target'] for x in ND['kpis']);act=sum(x['actual'] for x in ND['kpis']);mcpT=sum(m['totalSales'] for m in ND['mcp'])
print('team',tot,act,act/tot,'mcp',mcpT)
rec=ND['meta']['salesReconciliation'];print('old rec',D['meta']['salesReconciliation']['kpiTotal'],sum(x['actual'] for x in D['kpis']),D['meta']['salesReconciliation']['mcpTotal'],sum(m['totalSales'] for m in D['mcp']))
rec.update(kpiTotal=act,mcpTotal=mcpT,difference=mcpT-act)
NB=build_bn(S['k9']['Bonus'],B)
for r in NB['reps']+NB['tot']:r['v']=[0 if x=='' else x for x in r['v']]
p='/home/claude/phapnv-kpi-thang-09/index.html'
s=open(p,encoding='utf8').read();dec=json.JSONDecoder()
def rep(s,key,obj):
    i=s.index(key)+len(key);_,e=dec.raw_decode(s[i:]);return s[:i]+json.dumps(obj,ensure_ascii=False,separators=(',',':'))+s[i+e:]
s=rep(s,'window.T12_DATA=',N)
s=rep(s,'"2026-12":{"meta"'.replace('{"meta"',''),ND) if False else s
i=s.index('"2026-12":{"meta"')+len('"2026-12":');_,e=dec.raw_decode(s[i:]);s=s[:i]+json.dumps(ND,ensure_ascii=False,separators=(',',':'))+s[i+e:]
s=rep(s,'window.BN12=',NB)
s=s.replace('T12_26_Tracking_KPI_7.xlsx (bản 17/12, số liệu đến 17/12)','T12_26_Tracking_KPI_9.xlsx (bản 18/12, số liệu đến 18/12)')
m=re.search(r'var B="(\d+)"',s);nb=str(int(m.group(1))+1);s=s.replace(m.group(0),'var B="%s"'%nb)
open(p,'w',encoding='utf8').write(s);open('/home/claude/phapnv-kpi-thang-09/version.json','w').write(json.dumps({"build":nb}))
print('done',nb)

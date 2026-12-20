import json,pickle,re,sys
sys.path.insert(0,'/tmp/w')
from l1 import build_l1
from l2 import build_l2
from bn import build_bn
UPD,EL=sys.argv[1],int(sys.argv[2])   # vd 19/12 17
S=pickle.load(open('/tmp/w/S79.pkl','rb'));So=pickle.load(open('/tmp/w/S79_old.pkl','rb'))
O=json.load(open('/tmp/w/old_T12.json'));D=json.load(open('/tmp/w/old_D12.json'));B=json.load(open('/tmp/w/old_BN12.json'))
N=build_l1(S['k9'],O,UPD,EL)
for h,o in zip(N['hv'],O['hv']):
    if o.get('cap') is None:h['cap']=None
ND,_,_,_=build_l2(S['k9'],D,UPD,EL,S['k9']['DT Onetech'][4:],So['k7'])
act=sum(x['actual'] for x in ND['kpis']);mcpT=sum(m['totalSales'] for m in ND['mcp'])
ND['meta']['salesReconciliation'].update(kpiTotal=act,mcpTotal=mcpT,difference=mcpT-act)
print('team actual',act,'mcp',mcpT)
NB=build_bn(S['k9']['Bonus'],B)
for r in NB['reps']+NB['tot']:r['v']=[0 if x=='' else x for x in r['v']]
p='/home/claude/phapnv-kpi-thang-09/index.html'
s=open(p,encoding='utf8').read();dec=json.JSONDecoder()
k='window.T12_DATA=';i=s.index(k)+len(k);T,e=dec.raw_decode(s[i:])
T['meta'].update(N['meta']);T['reps']=N['reps'];T['hv']=N['hv'];T['gk']=N['gk']
fm={x['code']:x for x in N['fund']}
for o in T['fund']:
    n=fm[o['code']];[o.__setitem__(a,n[a]) for a in('ct','th','mcp','act')]
cm={c['c']:c for c in N['cust']}
for c in T['cust']:
    n=cm.get(c['c'])
    if n:[c.__setitem__(a,n[a]) for a in('tgt','ds','m31','od','pc') if a in n]
s=s[:i]+json.dumps(T,ensure_ascii=False,separators=(',',':'))+s[i+e:]
i=s.index('"2026-12":{"meta"')+len('"2026-12":');_,e=dec.raw_decode(s[i:]);s=s[:i]+json.dumps(ND,ensure_ascii=False,separators=(',',':'))+s[i+e:]
k='window.BN12=';i=s.index(k)+len(k);_,e=dec.raw_decode(s[i:]);s=s[:i]+json.dumps(NB,ensure_ascii=False,separators=(',',':'))+s[i+e:]
s=s.replace('T12_26_Tracking_KPI_10.xlsx (bản 20/12, số liệu đến 19/12)','T12_26_Tracking_KPI_11.xlsx (bản 20/12 tối, số liệu đến %s)'%UPD)
m=re.search(r'var B="(\d+)"',s);nb=str(int(m.group(1))+1);s=s.replace(m.group(0),'var B="%s"'%nb)
open(p,'w',encoding='utf8').write(s);open('/home/claude/phapnv-kpi-thang-09/version.json','w').write(json.dumps({"build":nb}));print('done',nb)

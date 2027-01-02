import json,pickle,copy,sys,os
sys.path.insert(0,'/tmp/w')
from l2 import autoMap,n
from l1 import build_l1
p='/home/claude/phapnv-kpi-thang-09/index.html'
s=open(p,encoding='utf8').read();dec=json.JSONDecoder()
DU='Lê Ngọc Dự';PH='Nguyễn Văn Pháp'
S=pickle.load(open('/tmp/w/S79.pkl','rb'))['k9']
Dec=pickle.load(open('/tmp/w/S79_dec_final.pkl','rb'))['k9']
D0=json.load(open('/tmp/w/old_D12_dec_final.json'))
K=S['KPI THÁNG'];kr={str(r[1]).strip():r for r in K[5:] if r[1]}
KD=Dec['KPI THÁNG'];kr7={str(r[1]).strip():r for r in KD[5:] if r[1]}
mk=autoMap(D0['kpis'],'code',kr7);ma=autoMap(D0['aso'],'code',kr7)
i=s.index('"2026-12":{"meta"')+len('"2026-12":');D,e=dec.raw_decode(s[i:])
ph_codes={x['code'] for x in D['kpis']}
rows=[r for r in K[5:37] if r[1] and str(r[1]).strip() not in ph_codes]
print('Dự reps',len(rows))
def zero(o,keep):
    for k,v in list(o.items()):
        if k in keep:continue
        if isinstance(v,bool):continue
        if isinstance(v,(int,float)):o[k]=0.0
def mkrec(tpl,r,mp):
    o=copy.deepcopy(tpl);zero(o,{'mcpOff'});o['position']=r[0];o['code']=str(r[1]).strip();o['rep']=r[2];o['team']=DU
    for k,j in mp.items():
        o[k]=n(r[j])
    return o
def nzkeys(L):
    ks=set()
    for o in L:
        for k,v in o.items():
            if isinstance(v,(int,float)) and not isinstance(v,bool) and v!=0:ks.add(k)
    return ks
kk=nzkeys(D['kpis']);ak=nzkeys(D['aso'])
D['kpis']=[mkrec(D['kpis'][0],r,mk) for r in rows]
D['aso']=[mkrec(D['aso'][0],r,ma) for r in rows]
for L,ks in((D['kpis'],kk),(D['aso'],ak)):
    for o in L:
        for k,v in list(o.items()):
            if isinstance(v,(int,float)) and not isinstance(v,bool) and k not in ks:o[k]=0.0
        o['actual']=0.0
# monthly: chỉ có T1/2027 cho Dự (các tháng trước không có dữ liệu Dự trong app)
mon=[]
for r,k in zip(rows,D['kpis']):
    m=copy.deepcopy(D['monthly'][0]);m['rep']=r[2];m['code']=str(r[1]).strip();m['team']=DU;m['ward']=''
    for x in m['months']:x.update(target=0.0,actual=0.0,achievement=0.0,available=False)
    m['months'][-1].update(target=k['target'],actual=0.0,achievement=0.0,available=True)
    m['totalTarget']=k['target'];m['totalActual']=0.0;m['totalAchievement']=0.0;m['monthsAchieved']=0
    mon.append(m)
D['monthly']=mon
for key in('mcp','mbs','growth','display','combo','comboOn','bonus'):D[key]=[]
M=D['meta'];M.update(team=DU,bonusTeam=DU,scopeLabel='Team SS Dự',bonusScope='Team SS Dự',teams=[DU])
M['detailAvailability']={'display':{DU:False},'mbs':{DU:False},'growth':{DU:False}}
M['mcpOffCustomers']=int(sum(k.get('mcpOff',0) for k in D['kpis']));M['mcpOnCustomers']=0
M['salesReconciliation']=dict(M['salesReconciliation'],kpiTotal=0,mcpTotal=0,difference=0)
s=s[:i]+json.dumps(D,ensure_ascii=False,separators=(',',':'))+s[i+e:]
# T12_DATA
k='window.T12_DATA=';a=s.index(k)+len(k);T,e=dec.raw_decode(s[a:])
O2=copy.deepcopy(T);tpl=T['reps'][0];reps=[]
for r in rows:
    x=copy.deepcopy(tpl);x.update(pos=r[0],code=str(r[1]).strip(),name=r[2],team=DU);reps.append(x)
O2['reps']=reps;fund0=T['fund'];O2['fund']=[];O2['cust']=[];O2['hv']=[];O2['gk']=[]
def zz(o):
    if isinstance(o,dict):return {k:zz(v) for k,v in o.items()}
    if isinstance(o,list):return [zz(v) for v in o]
    if isinstance(o,bool):return o
    if isinstance(o,(int,float)):return 0
    return o
fz=zz(fund0[0]);fl=[]
for x in reps:
    f=copy.deepcopy(fz);f.update(name=x['name'],code=x['code'],team=DU);fl.append(f)
O2['fund']=fl
N=build_l1(S,O2,'02/01',0)
def zr(x):
    for key in('th','cl','pct'):x[key]=0.0
T['reps']=N['reps'];
for x in T['reps']:
    x['team']=DU;x['th']=0.0;x['pct']=0.0;x['cl']=x['ct']
T['fund']=N['fund']
for f in T['fund']:
    f['team']=DU;f['th']=0.0
    f['act']=[0,0,0]
T['cust']=[];T['hv']=[];T['gk']=[];T['cev']=[];T['dp']=[]
ovt=T['ov'];kk0=next(iter(ovt));print('ov keys',list(ovt)[:3],type(ovt[kk0]))
ovz=zz(ovt[kk0]);T['ov']={x['name']:copy.deepcopy(ovz) for x in T['reps']}
ow=T.get('ovW')
if isinstance(ow,dict):T['ovW']={k:({x['name']:zz(next(iter(v.values()))) for x in T['reps']} if isinstance(v,dict) and v else v) for k,v in ow.items()}
elif isinstance(ow,list):T['ovW']=[]
T['meta']['team']=DU
s=s[:a]+json.dumps(T,ensure_ascii=False,separators=(',',':'))+s[a+e:]
# BN12 rows đã có cả 2 team; đổi đơn vị 'SP' mặc định mở Dự
s=s.replace('Team SS Pháp','Team SS Dự').replace('TEAM SS PHÁP','TEAM SS DỰ')
s=s.replace("function scopeLabel(){return 'Team SS Pháp'}","function scopeLabel(){return 'Team SS Dự'}")
s=s.replace("BONUS_SCOPE='Team SS Pháp'","BONUS_SCOPE='Team SS Dự'")
s=s.replace("const V11={wk:'all',team:'Nguyễn Văn Pháp'","const V11={wk:'all',team:'Lê Ngọc Dự'")
s=s.replace("inScope({team:'Nguyễn Văn Pháp',rep:r.name})","inScope({team:'Lê Ngọc Dự',rep:r.name})")
s=s.replace("SS Pháp · Nguyễn Văn Pháp</option>","SS Dự · Lê Ngọc Dự</option>")
open(p,'w',encoding='utf8').write(s);print('du ok',len(D['kpis']),sum(x['ct'] for x in T['reps'])/1e6)

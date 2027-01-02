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
PK,PA,PM=D['kpis'],D['aso'],D['monthly']
D['kpis']=[mkrec(PK[0],r,mk) for r in rows]
D['aso']=[mkrec(PA[0],r,ma) for r in rows]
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
D['kpis']=PK+D['kpis'];D['aso']=PA+D['aso'];D['monthly']=PM+mon
M=D['meta'];M['team']=''
da=M.get('detailAvailability')
if isinstance(da,dict):
    for kx,vx in da.items():
        if isinstance(vx,dict):vx[DU]=False
s=s[:i]+json.dumps(D,ensure_ascii=False,separators=(',',':'))+s[i+e:]
# T12_DATA
k='window.T12_DATA=';a0=s.index(k)+len(k);T,e=dec.raw_decode(s[a0:])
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
dr=N['reps']
for x in dr:
    x['team']=DU;x['th']=0.0;x['pct']=0.0;x['cl']=x['ct']
T['reps']=T['reps']+dr
df=N['fund']
for f in df:
    f['team']=DU;f['th']=0.0
    f['act']=[0,0,0]
T['fund']=T['fund']+df
ovt=T['ov'];kk0=next(iter(ovt));ovz=zz(ovt[kk0])
for x in dr:T['ov'][x['name']]=copy.deepcopy(ovz)
ow=T.get('ovW');print('ovW',type(ow),(list(ow)[:3] if isinstance(ow,dict) else len(ow or [])))
if isinstance(ow,dict):
    for kx,v in ow.items():
        if isinstance(v,dict) and v:
            z=zz(next(iter(v.values())))
            if isinstance(next(iter(v.values())),dict):
                for x in dr:v[x['name']]=copy.deepcopy(z)
s=s[:a0]+json.dumps(T,ensure_ascii=False,separators=(',',':'))+s[a0+e:]
def R(x,y):
    global s
    if x not in s:print('MISS',x[:70]);return
    s=s.replace(x,y)
R("DATA.meta.team || 'Nguyễn Văn Pháp'","(DATA.meta.team===''?'':(DATA.meta.team || 'Nguyễn Văn Pháp'))")
R("DATA.meta.team||'Nguyễn Văn Pháp'","(DATA.meta.team===''?'':(DATA.meta.team||'Nguyễn Văn Pháp'))")
R("const V11={wk:'all',team:'Nguyễn Văn Pháp'","const V11={wk:'all',team:''")
R("SS Pháp · Nguyễn Văn Pháp</option>","${PHAP_TEAM?TN[PHAP_TEAM]:'Cả 2 team SS'}</option>")
R("TEAM SS PHÁP · T'+'1/2027","'+(PHAP_TEAM&&TN[PHAP_TEAM]?TN[PHAP_TEAM].toUpperCase():'CẢ 2 TEAM SS')+' · T'+'1/2027")
R("NPP Tâm Hạnh → Team SS Pháp → ĐDKD'","NPP Tâm Hạnh → '+(PHAP_TEAM&&TN[PHAP_TEAM]?TN[PHAP_TEAM]:'Cả 2 team SS')+' → ĐDKD'")
R("KPI THÁNG T1 • Team SS Pháp •","KPI THÁNG T1 • Tổng 2 team SS •")
R("function scopeLabel(){return 'Team SS Pháp'}","function scopeLabel(){return PHAP_TEAM&&TN[PHAP_TEAM]?TN[PHAP_TEAM]:'Cả 2 team SS'}")
R("""<button class="btn on" data-v-team="Nguyễn Văn Pháp">Team SS Pháp</button>""","""${[['','Cả 2 team'],['Nguyễn Văn Pháp','Team SS Pháp'],['Lê Ngọc Dự','Team SS Dự']].map(a=>`<button class="btn ${V11.team===a[0]?'on':''}" data-v-team="${a[0]}">${a[1]}</button>`).join('')}""")
R("<b>${V11.rep||TN['Nguyễn Văn Pháp']}</b>","<b>${V11.rep||(V11.team?TN[V11.team]:'Cả 2 team SS')}</b>")
R("V11.team=x.dataset.vTeam;V11.rep='';run();return","window.setTeam?setTeam(x.dataset.vTeam):(V11.team=x.dataset.vTeam,V11.rep='',run());return")
open(p,'w',encoding='utf8').write(s);print('merge ok',len(D['kpis']),len(T['reps']),len(T['fund']))

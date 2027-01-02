import json,re,sys
p='/home/claude/phapnv-kpi-thang-09/index.html'
s=open(p,encoding='utf8').read();dec=json.JSONDecoder()
def getb(k):
    global s
    i=s.index(k)+len(k);o,e=dec.raw_decode(s[i:]);return o,i,e
def putb(k,o):
    global s
    i=s.index(k)+len(k);_,e=dec.raw_decode(s[i:]);s=s[:i]+json.dumps(o,ensure_ascii=False,separators=(',',':'))+s[i+e:]
T,_,_=getb('window.T12_DATA=')
def z(o,keep=()):
    if isinstance(o,dict):return {k:(v if k in keep else z(v,keep)) for k,v in o.items()}
    if isinstance(o,list):return [z(x,keep) for x in o]
    if isinstance(o,bool):return o
    if isinstance(o,(int,float)):return 0
    return o
D0='02/01'
T['cev']=[]
for c in T['cust']:c['got']={}
# ---- fx
fx=T['fx'];fx['dates']=[]
for r in fx['reps']:
    r['days']={}
    for k in r.get('kv',{}):r['kv'][k]=[r['kv'][k][0],0]
for r in fx['on']:
    for k in('aso','n7','aso7','tea7','teaOn','np','asop','pcTh','pcPct'):r[k]=0
    r['pcCl']=r['pcCt']
for r in fx['xanh']['reps']:
    r['asoTh']=0;[r.__setitem__(k,[r[k][0],0,0]) for k in('chinsu','omc','vip3','vip5')]
for r in fx['xanh']['list']:r['th']=0;r['tx']=0;r['ok']=False
for r in fx['nb']['reps']:
    for k in('off','on','offBuy','onBuy'):r[k]=0
for r in fx['nb']['list']:r['th']=0
for n,v in T['xz'].items():T['xz'][n]=[v[0],0,v[0],0]
for n,v in T['cbk'].items():T['cbk'][n]=[v[0],0,v[0],0]
json_T=T

import pickle,copy,datetime
K=pickle.load(open('/tmp/w/S79.pkl','rb'))['k9']['KPI THÁNG']
def f(x):
    try:return float(x)
    except:return 0.0
cp={str(r[1]).strip():r[0] for r in K[5:] if r[1]}
blk={r[1]:r for r in K[5:] if r[1]}
reps=[r for r in T['reps'] if 'Pháp' in r['team']]
# ---- mtn
VN=['Thứ 2','Thứ 3','Thứ 4','Thứ 5','Thứ 6','Thứ 7','CN']
days=[]
for d in range(1,32):
    dt=datetime.date(2027,1,d)
    if dt.weekday()==6:continue
    days.append({'dd':'%02d'%d,'wd':VN[dt.weekday()],'par':'Odd Week' if dt.isocalendar()[1]%2 else 'Even Week'})
m=T['mtn'];m['days']=days;m['wd']=len(days)
ctm={r['name']:r['ct'] for r in T['reps']}
for r in m['reps']:
    r['th']=0;r['day']=[];r['mix']=[]
    if r['name'] in ctm:r['ct']=ctm[r['name']]
for k in m['kh']:
    k['l7']=0;k['tea']=[];k['o']={};k['cb']={}
# ---- rv
R,_,_=getb('window.T12_RVR=')
prev=R['31/12'];new=copy.deepcopy(prev)
ctk=('ds','aso','pcoff','pcon','xanh','vang','tea');COL=dict(ds=9,aso=43,pcoff=55,pcon=80,xanh=47,vang=51,tea=84)
det=[];TOT=dict.fromkeys(ctk,0.0)
tg=0.0
for r in reps:
    b=blk[r['code']];CT={k:f(b[c])/(1e6 if k=='ds' else 1) for k,c in COL.items()};v=[]
    for k in CT:TOT[k]+=CT[k]
    def bl(key):
        ct=CT[key];mt=ct/27;v.extend([mt,0,-mt,0,ct,0,0])
    bl('ds');bl('aso');bl('pcoff');v.extend([4.5,0,-4.5,0,4.5,0,-4.5]);bl('pcon');bl('xanh');bl('vang');bl('tea')
    v.extend([None,0,0,0,0,0,0,0,0,None,None,None])
    det.append({'n':r['name'],'pos':cp[r['code']],'v':v})
old_tot=[d for d in prev['det'] if not d['pos']]
tv=[];
for key in ('ds','aso','pcoff'):
    ct=TOT[key];tv.extend([ct/27,0,-ct/27,0,ct,0,0])
tv.extend([4.5,0,-4.5,0,4.5,0,-4.5])
for key in('pcon','xanh','vang','tea'):
    ct=TOT[key];tv.extend([ct/27,0,-ct/27,0,ct,0,0])
tv.extend([None,0,0,0,0,0,0,0,0,None,None,None])
for o in old_tot:
    d=copy.deepcopy(o);d['v']=list(tv);det.append(d)
new['det']=det
new['date']='BÁO CÁO NGÀY  02/01/2027  ·  Thứ 7'
new['title']=prev['title'].replace('THÁNG 12','THÁNG 01')
new['src']='Nguồn: DT Onetech / MCP / KPI THÁNG (Tham số BC ngày)  |  Ngày tính: 02/01/2027 (Thứ 7)  |  Đơn mới nhất: chưa có đơn 2027'
new['info']={'Chuỗi ngày DT Onetech':'Chưa có đơn 2027','Ngày đã qua':'0','Tổng ngày kỳ':'27'}
new['days']=['02/01'];new['tg']=0.0
fm=lambda x,d=1:('{:,.%df}'%d).format(x)
new['cards']=[{'t':'DOANH SỐ (TRIỆU)','p':0,'s':'TH 0.0 / CT %s   ·   TH ngày 0.0'%fm(TOT['ds'])},
 {'t':'ASO OFF + ON · QUẦY MUA HÀNG MỚI','p':0,'s':'TH 0 / CT %s   ·   TH ngày 0'%fm(TOT['aso'],0)},
 {'t':'PC OFF · QUẦY CÓ ĐƠN','p':0,'s':'TH 0 / CT %s   ·   TH ngày 0'%fm(TOT['pcoff'],0)},
 {'t':'PC ON · QUẦY CÓ ĐƠN','p':0,'s':'TH 0 / CT %s   ·   TH ngày 0'%fm(TOT['pcon'],0)}]
sm=[]
for row,key in zip(prev['summ'],['ds','aso','pcoff',None,'pcon','xanh','vang','tea']):
    r=list(row)
    if key:
        ct=TOT[key];r[1:14]=[ct/27,ct/27,0,0,0,15,0,ct,0,0,0,15]+[r[13]] if False else [ct/27,ct/27,0,0,0,15,0,ct,0,0,0,15]
        r=[row[0]]+r[1:13]+['—']
    else:
        r=[row[0],4.5,4.5,0,0,0,15,0,4.5,0,0,0,15,'—']
    sm.append(r)
new['summ']=sm
new['notes']=['Hôm nay: chưa có đơn hàng 2027 (ASO NEW OFF 0 quầy + ON 0 quầy | LPPC Meat 0 | Tea365 ON 0)']+[x.replace('T12','T1/2027').replace('tháng 12','tháng 01') for x in prev['notes'][1:]]
for k in ('title','date','src','ok','info','cards','summ','notes','heads','sub','aux','det','tg'):
    if k in new:T['rv'][k]=copy.deepcopy(new[k])
T['rv']['info']={'Giám sát':'Nguyễn Văn Pháp','Ngày báo cáo':'2027-01-02','Chuỗi ngày DT Onetech':'Chưa có đơn 2027','CT LPPC (không Meat/Bia)':'4.5','Tổng ĐDKD':'15','Ngày đã qua':'0','Thứ (lịch Visit MCP)':'Thứ 7','% Target Hội viên / tổng HV':'0.8','% Times gone':'0.0','Tổng ngày kỳ':'27','Ngày công còn lại*':'27','Tuần MCP':'Odd Week','% Target Combo OFF / mục tiêu':'0.8','Đơn mới nhất':'Chưa có đơn 2027','% Target PC / call':'0.75','% Target ASO OFF+ON / call':'0.8'}
T['rv']['du']=[];T['rv']['du_asof']='';T['rv']['du_days']=0
putb('window.T12_RVR=',{'02/01':new})
# ---- tgt (so sánh chỉ tiêu mới – cũ): cũ = chỉ tiêu T12 (cột mới của bản T12), mới = Data_Chỉ tiêu T1
import collections
G,_,_=getb('window.TGT_DATA=')
O_=pickle.load(open('/tmp/w/S79_jan_O.pkl','rb'))['k9']
ctv={str(r[2]):f(r[9]) for r in K[5:] if r[1]};cto={str(r[2]):f(r[9]) for r in O_['KPI THÁNG'][5:] if r[1]}
team={r['name']:r['team'] for r in T['reps']}
oldm=collections.defaultdict(float);meta={}
for r in G['rows']:
    oldm[(r[1],r[4])]+=r[6];meta[r[4]]=(r[2],r[3])
newm=collections.defaultdict(float);sdiv={}
for r in O_['Data_Chỉ tiêu'][2:]:
    if r[3]!='' and r[5]!='' and isinstance(r[6],(int,float)):
        ratio=(ctv.get(r[3],0)/cto[r[3]]) if cto.get(r[3]) else 1
        newm[(r[3],r[5])]+=r[6]*ratio;sdiv[r[5]]=r[4]
rows=[]
for (rep,sku) in sorted(set(oldm)|set(newm)):
    tm=team.get(rep)
    if not tm:continue
    ng,nh=meta.get(sku,(sdiv.get(sku,'Khác'),'(chưa phân nhãn)'))
    rows.append([tm,rep,ng,nh,sku,int(round(oldm.get((rep,sku),0))),int(round(newm.get((rep,sku),0))),0])
G['rows']=rows;G['at']='02/01/2027';G['m']='01/2027'
putb('window.TGT_DATA=',G)

putb('window.T12_DATA=',T)

# ---- vt (viếng thăm)
V,_,_=getb('window.T12_VT=')
d0=V['days'][-1]
sm={};dt_={}
for rp in V['reps']:
    sm[rp]={k:(0 if isinstance(x,(int,float)) else '') for k,x in V['sum'][d0][rp].items()}
    e=V['det'][d0].get(rp,{});dt_[rp]={k:([] if isinstance(x,list) else (0 if isinstance(x,(int,float)) else x)) for k,x in e.items()}
V['days']=['02/01'];V['sum']={'02/01':sm};V['det']={'02/01':dt_};V['updated']='02/01/2027';V['mlabel']='T1';V['mnum']=1
putb('window.T12_VT=',V)
open(p,'w',encoding='utf8').write(s);print('zeroed ok')
# ---- zero các trường thực hiện còn sót trong DATA kpis (map theo tên cột T12)
s=open(p,encoding='utf8').read()
i=s.index('"2026-12":{"meta"')+len('"2026-12":');DD,e=dec.raw_decode(s[i:])
for k in DD['kpis']:
    for a,v in list(k.items()):
        if isinstance(v,(int,float)) and not isinstance(v,bool) and v and (a.endswith('Actual') or a.endswith('Orders') or a.endswith('Sales') or a.endswith('Eligible')):k[a]=0.0
s=s[:i]+json.dumps(DD,ensure_ascii=False,separators=(',',':'))+s[i+e:]
GD=json.loads(s[s.index('window.GAME_DATA=')+17:][:0] or 'null') if False else None
i=s.index('window.GAME_DATA=')+17;GD,e=dec.raw_decode(s[i:]);GD=z(GD);s=s[:i]+json.dumps(GD,ensure_ascii=False,separators=(',',':'))+s[i+e:]
open(p,'w',encoding='utf8').write(s);print('kpis zero ok')

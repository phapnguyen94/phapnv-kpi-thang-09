import json,pickle,re,sys
p='/home/claude/phapnv-kpi-thang-09/index.html'
s=open(p,encoding='utf8').read();dec=json.JSONDecoder()
S=pickle.load(open('/tmp/w/S79.pkl','rb'))['k9'];Bs=S['Bonus']
i=s.index('window.T12_DATA=')+16;T,_=dec.raw_decode(s[i:])
team={r['name']:r['team'] for r in T['reps']}
def f(x):
    try:return float(x)
    except:return 0.0
def row(r):return [ (r[j] if j in(19,) else (r[j] if isinstance(r[j],str) and r[j]!='' else f(r[j]))) for j in range(2,51)]
reps=[];
for r in Bs[3:35]:
    reps.append({'code':r[0],'name':r[1],'ss':team.get(r[1],'Lê Ngọc Dự'),'v':row(r)})
tot=[{'name':r[1],'ss':('Nguyễn Văn Pháp' if 'PHÁP' in r[1] else 'Lê Ngọc Dự' if 'DỰ' in r[1] else ''),'v':row(r)} for r in Bs[35:38]]
rules={j:str(x) for j,x in enumerate(Bs[1]) if x!=''}
par=[[str(r[1]),r[2] if len(r)>2 else ''] for r in Bs[41:91] if r[1]!='']
BN={'reps':reps,'tot':tot,'par':par,'rules':{str(k):v for k,v in rules.items()},'ncol':'jan27'}
k='window.BN12=';a=s.index(k)+len(k);_,e=dec.raw_decode(s[a:]);s=s[:a]+json.dumps(BN,ensure_ascii=False,separators=(',',':'))+s[a+e:]
# new renderBn12
NEW=r'''function renderBn12(){
 const B=window.BN12,f0=v=>Math.round(v||0).toLocaleString('vi-VN'),fD=v=>f0(v)+' đ',fT=v=>((v||0)/1e6).toLocaleString('vi-VN',{minimumFractionDigits:1,maximumFractionDigits:1}),pc=v=>isFinite(v)?(v*100).toLocaleString('vi-VN',{minimumFractionDigits:1,maximumFractionDigits:1})+'%':'–';
 const O=window.__bn12o||(window.__bn12o={SP:true,SD:false,all:false});
 const SPn='Nguyễn Văn Pháp',R=B.reps.filter(r=>r.ss===SPn),D=B.reps.filter(r=>r.ss!==SPn);
 const sm=(L,k)=>L.reduce((s,r)=>s+(+r.v[k]||0),0),z=v=>v?`<b>${fD(v)}</b>`:'<span class="z">0</span>';
 const cd=(ic,t,sub,v,line,tone)=>`<div class="bc ${tone||''}"><u>${bnI(ic)}</u><small>${t}</small><i>${sub}</i><b>${v}</b><span>${line}</span></div>`;
 const n=R.length,tot=sm(R,47),has=R.filter(r=>r.v[47]>0).length;
 const okc=(k)=>R.filter(r=>r.v[k]>0).length;
 const PR=[['bia','BIA',[2],'thùng'],['mi','MÌ',[6],'%'],['om','OMACHI',[10],'%'],['nn','ASO NAM NGƯ',[12],'aso'],['top','TOP NAM NGƯ',[],'%'],['vi','VIVANT 490',[20],'aso'],['me','MEAT',[27],'%'],['cf','CÀ PHÊ SG',[29],'aso'],['hp','HPC',[34],'%'],['net','NET',[36],'aso'],['t1','TBTL OMACHI XUÂN',[38],'ch'],['t2','TBTL VIVANT·BUPNON',[40],'ch'],['tm','TỦ MÁT',[42],'ch'],['td','THI ĐUA',[46],'ch']];
 const cards=`<div class="bcg">`+
  cd('gift','Tổng thưởng đã đạt','13 chương trình thưởng ĐDKD',fD(tot),`${has} / ${n} ĐDKD đã có thưởng`,'t')+
  cd('noodle','Bia · Mì · Omachi','Bia 4K/10K đ/thùng · Mì 500K · Omachi 150K/300K',fD(sm(R,2)+sm(R,6)+sm(R,10)),`${f0(sm(R,0)+sm(R,1))} thùng bia · Mì ${okc(6)}/${n} · Omachi ${okc(10)}/${n} đạt`,'g')+
  cd('flame','Nam Ngư (ASO + TOP)','≥15 ASO, đơn ≥270K: 10K/ASO · TOP: ≥100% CT toàn bộ Nam Ngư',fD(sm(R,12)),`${f0(sm(R,11))} ASO · TOP ${R.filter(r=>r.v[15]>=1).length}/${n} đạt 100% CT`,'a')+
  cd('spark','Vivant 490ml','45–49 ASO: 300K · ≥50 ASO: 500K',fD(sm(R,20)),`${f0(sm(R,19))} ASO · ${okc(20)}/${n} ĐDKD đạt`,'b')+
  cd('list','Meat','≥100% CT Meat + đơn đạt MOQ 50K/SKU',fD(sm(R,27)),`TH ${fT(sm(R,22))} / CT ${fT(sm(R,21))} Tr (${pc(sm(R,21)?sm(R,22)/sm(R,21):0)}) · ${okc(27)}/${n} đạt`,'p')+
  cd('home','HPC · Cà phê · NET','HPC 7K/thùng · Cà phê 10K/ASO mới · NET 15–20K/ASO',fD(sm(R,34)+sm(R,29)+sm(R,36)),`HPC ${okc(34)}/${n} · Cà phê ${okc(29)}/${n} · NET ${okc(36)}/${n} đạt`,'o')+
  cd('target','Trưng bày · Tủ mát · Thi đua','TBTL Omachi Xuân · Vivant/Bupnon · Tủ mát NGK · Thi đua',fD(sm(R,38)+sm(R,40)+sm(R,42)+sm(R,46)),`${f0(sm(R,37)+sm(R,39)+sm(R,41))} CH đạt`,'y')+`</div>`;
 const cells=(L)=>{const s=k=>sm(L,k),pr=(a,b)=>`<span class="pill ${s(b)&&s(a)/s(b)>=1?'':'r'}">${pc(s(b)?s(a)/s(b):0)}</span>`;
  return `<td>${f0(s(0)+s(1))}</td><td>${z(s(2))}</td><td>${pr(4,3)}</td><td>${z(s(6))}</td><td>${pr(8,7)}</td><td>${z(s(10))}</td><td>${f0(s(11))}</td><td>${z(s(12))}</td><td>${pr(14,13)}</td><td>${f0(s(19))}</td><td>${z(s(20))}</td><td>${pr(22,21)}</td><td>${z(s(27))}</td><td>${f0(s(28))}</td><td>${z(s(29))}</td><td>${pr(31,30)}</td><td>${z(s(34))}</td><td>${f0(s(35))}</td><td>${z(s(36))}</td><td>${f0(s(37))}</td><td>${z(s(38))}</td><td>${f0(s(39))}</td><td>${z(s(40))}</td><td>${f0(s(41))}</td><td>${z(s(42))}</td><td>${f0(s(43)+s(44)+s(45))}</td><td>${z(s(46))}</td><td class="tt">${s(47)?fD(s(47)):'0'}</td>`};
 const rowsH=(L,key,label,open)=>{let h=`<tr class="team" data-bn12="${key}"><td class="nm">${open?'▾':'▸'} ${label} (${L.length})</td>${cells(L)}</tr>`;
  if(open)L.forEach(r=>{h+=`<tr class="rep"><td class="nm">${typeof repNameLink==='function'?repNameLink(r.name):esc2(r.name)}</td>${cells([r])}</tr>`});return h};
 const th=(c,t,sp)=>`<th colspan="${sp}" style="background:${c}">${t}</th>`;
 const sub=['Thùng','Thưởng','%TH','Thưởng','%TH','Thưởng','ASO','Thưởng','%TH','ASO','Thưởng','%TH','Thưởng','ASO mới','Thưởng','%TH','Thưởng','ASO','Thưởng','CH','Thưởng','CH','Thưởng','CH','Thưởng','CH giải','Thưởng'];
 const grp=[['#7a3de0','BIA',2],['#2e9e6b','MÌ',2],['#e8650f','OMACHI',2],['#2563EB','ASO NAM NGƯ',2],['#2563EB','TOP NAM NGƯ',1],['#0f8f8f','VIVANT 490',2],['#cf2a78','MEAT',2],['#a85a00','CÀ PHÊ SG',2],['#2b8fb0','HPC',2],['#b8226b','NET',2],['#6a1b9a','TBTL OMACHI XUÂN',2],['#00838f','TBTL VIVANT·BUPNON',2],['#0f8f8f','TỦ MÁT',2],['#f9a825','THI ĐUA',2]];
 const main=`<div class="tools"><button class="btn" data-bn12all="1">Mở hết ĐDKD</button><button class="btn" data-bn12all="0">Thu gọn</button></div><div class="ovf bnf"><table class="bn"><thead><tr><th rowspan="2" style="background:#1c2f8c!important;text-align:left;min-width:190px">Team / ĐDKD</th>${grp.map(g=>th(g[0],g[1],g[2])).join('')}<th rowspan="2" style="background:${BNC.t}!important">TỔNG THƯỞNG</th></tr><tr>${sub.map(t=>`<th style="filter:brightness(1.12)">${t}</th>`).join('')}</tr></thead><tbody>`+
  `<tr class="tot"><td class="nm">TỔNG (${R.length+D.length} ĐDKD)</td>${cells(R.concat(D))}</tr>`+rowsH(R,'SP','Team SS Pháp',O.SP)+(D.length?rowsH(D,'SD','Team SS Dự',O.SD):'')+`</tbody></table></div>`;
 const ok='<span class="gn">Đạt</span>',bad=t=>`<span class="rd">${t}</span>`;
 const miss=`<div class="ovf bnf"><table class="bn"><thead><tr>${['ĐDKD','Bia (≥20 thùng/nhóm)','Mì (NPP ≥100% CT)','Omachi (NPP ≥100%)','ASO Nam Ngư (≥15 ASO)','TOP Nam Ngư (≥100% CT)','Vivant (≥45 ASO)','Meat (≥100% CT)','Cà phê (≥5 ASO mới)','HPC (≥100% CT)','NET (≥20 ASO)','TBTL Omachi (≥1 CH)','TBTL Vivant/Bupnon','Tủ mát (≥5 CH)'].map(t=>`<th style="background:#1c2f8c!important">${t}</th>`).join('')}</tr></thead><tbody>${R.map(r=>{const v=r.v;
  return `<tr><td class="nm">${typeof repNameLink==='function'?repNameLink(r.name):esc2(r.name)}</td><td>${v[2]>0?ok:bad('thiếu '+f0(Math.max(0,20-Math.max(v[0],v[1])))+' thùng')}</td><td>${v[6]>0?ok:bad(pc(v[5]))}</td><td>${v[10]>0?ok:bad(pc(v[9]))}</td><td>${v[12]>0?ok:bad('thiếu '+f0(Math.max(0,15-v[11]))+' ASO')}</td><td>${v[15]>=1?ok:bad(pc(v[15]))}</td><td>${v[20]>0?ok:bad('thiếu '+f0(Math.max(0,45-v[19]))+' ASO')}</td><td>${v[27]>0?ok:bad(pc(v[23]))}</td><td>${v[29]>0?ok:bad('thiếu '+f0(Math.max(0,5-v[28]))+' ASO')}</td><td>${v[34]>0?ok:bad(pc(v[32]))}</td><td>${v[36]>0?ok:bad('thiếu '+f0(Math.max(0,20-v[35]))+' ASO')}</td><td>${v[38]>0?ok:bad('chưa có CH')}</td><td>${v[40]>0?ok:bad('chưa có CH')}</td><td>${v[42]>0?ok:bad('thiếu '+f0(Math.max(0,5-v[41]))+' CH')}</td></tr>`}).join('')}</tbody></table></div>`;
 const RU=B.rules||{},RN=[['2','Bia'],['5','Mì'],['9','Omachi'],['13','ASO Nam Ngư'],['15','TOP Nam Ngư'],['21','Vivant 490ml'],['23','Meat'],['30','Cà phê Chất SG dây 29gr'],['32','HPC'],['37','NET rửa chén'],['39','TBTL Omachi Xuân'],['41','TBTL Vivant · Bupnon'],['43','Tủ mát NGK'],['45','Thi đua Omachi Xuân']];
 const note=`<div class="bnote"><p><b>Nguồn:</b> sheet Bonus T1/2027 trong file Tracking, đơn đến ${(window.T12_DATA&&T12_DATA.meta&&T12_DATA.meta.updated)||'02/01'}. Đầu tháng chưa có đơn nên thưởng đang 0.</p><p>${RN.map(a=>`<b>${a[1]}:</b> ${esc2(RU[a[0]]||'')}`).join(' · ')}. <b>Tổng thưởng</b> không gồm quà TOP Nam Ngư.</p></div>`;
 const sec=(num,ic,t,body)=>`<section class="ovs"><header><u>${bnI(ic)}</u><div><h3>${t}</h3></div><b>${num}/4</b></header><div class="ovb">${body}</div></section>`;
 return `<div id="v11"><div class="sec"><b>★</b>BONUS ĐDKD · THƯỞNG THÁNG 01/2027 · TEAM SS PHÁP</div>`+sec(1,'gift','TỔNG QUAN THƯỞNG THÁNG 01/2027',cards)+sec(2,'coin','THƯỞNG THEO TEAM / ĐDKD <small style="font-weight:600;opacity:.8">(đồng)</small>',main)+sec(3,'alert','CÒN THIẾU ĐỂ NHẬN THƯỞNG · TEAM SS PHÁP',miss)+sec(4,'info','CÁCH TÍNH VÀ LƯU Ý',note)+`</div>`;
}
'''
a=s.index('function renderBn12');b=s.index('(function(){if(window.__bn12ev)',a)
s=s[:a]+NEW+s[b:]
# renderKt edits
i=s.index('id="kt-ui"');j=s.index('</script>',i);kt=s[i:j]
kt=kt.replace("bonusTot=sm(R,31)","bonusTot=sm(R,47)").replace("S[4]?S[4].querySelector('.ovb').innerHTML:''","S[3]?S[3].querySelector('.ovb').innerHTML:''")
kt=kt.replace("+'/6</b></header>","+'/4</b></header>").replace("<b>'+num+'/6</b>","<b>'+num+'/4</b>")
kt=kt.replace("sec(2,'gift','TỔNG QUAN THƯỞNG THÁNG 12',s2)","sec(2,'gift','TỔNG QUAN THƯỞNG THÁNG 01/2027',s2)")
kt=kt.replace("+sec(4,'flame','TỔNG ĐỘNG VIÊN T11 – T12 · QUAY GAME',s5)+sec(5,'list','THEO DÕI QUÝ 4 · T10 – T11 – T12',s6)+sec(6,'info','CÁCH TÍNH VÀ LƯU Ý',s7)","+sec(4,'info','CÁCH TÍNH VÀ LƯU Ý',s7)")
kt=kt.replace("8 chỉ tiêu: DS · ASO · PC OFF/ON · LPPC · Meat · Trận Vàng/Xanh","8 chỉ tiêu: DS · ASO · PC OFF/ON · LPPC · Meat · Trận Xanh (Nam Ngư)/Trận Vàng (Vivant)")
# s5/s6 might throw on new data shape: neutralise
kt=kt.replace("var s5=","var s5x=").replace("var s6=","var s6x=")
s=s[:i]+kt+s[j:]
open(p,'w',encoding='utf8').write(s);print('bn ok',len(reps),len(tot),len(par))
# ---- KPI lương / Trận Xanh-Vàng theo file T1
import os
CT=os.environ.get('CTV','O');PAY={'E':7100000,'HE':9100000,'O':9700000}[CT]
s=open(p,encoding='utf8').read()
a=s.index('"2026-12":{"meta"')+len('"2026-12":');D,e=dec.raw_decode(s[a:])
fm=D['meta']['foundationMetrics']
money=lambda v:('{:,}'.format(v)).replace(',','.')+'đ'
for m in fm:
    ak=m.get('actualKey')
    if ak=='actual':m['reward']='Đạt 100% • Lương '+money(PAY)
    elif ak=='activeActual':m['reward']='Đạt trên 80% • Lương 1.000.000đ'
    elif ak=='teaGreenActual':m['label']='ASO Trận Xanh • Nam Ngư 500/750/900ml';m['reward']='Đạt 90%: 960.000đ • 100%: 1.200.000đ'
    elif ak=='homeyYellowActual':m['label']='ASO Trận Vàng • Nước khoáng Vivant 490ml';m['reward']='Đạt 90%: 800.000đ • 100%: 1.000.000đ'
    elif ak=='pcActual':m['reward']='Đạt 100% • Lương 1.000.000đ'
    elif ak=='lppcSalary':m['targetValue']=4.7;m['reward']='Đạt >4,7 • Lương 1.500.000đ'
    elif ak=='lppcMeat':m['reward']='Đạt ≥3,8 • 400.000đ • Không áp dụng MOQ'
    elif ak=='pcOnActual':m['reward']='Đạt 100% • Lương 1.000.000đ'
D['meta']['teaGreenLabel']='ASO Trận Xanh • Nam Ngư 500/750/900ml'
D['meta']['mbsRules']='Hội viên T1/2027: theo sheet DATA MBS trong file Tracking T1.'
s=s[:a]+json.dumps(D,ensure_ascii=False,separators=(',',':'))+s[a+e:]
i=s.index('window.T12_DATA=')+16;T,e=dec.raw_decode(s[i:])
T['meta']['xv']={'xanh':'Nam Ngư 500/750/900ml ≥ MOQ (≥1 dòng đạt MOQ) · CT 24% MCP OFF','vang':'Nước khoáng Vivant 490ml ≥ MOQ (12 chai) · 35 ASO/ĐDKD'}
s=s[:i]+json.dumps(T,ensure_ascii=False,separators=(',',':'))+s[i+e:]
# salaryMetrics + v12Salary
def rep(old,new):
    global s
    assert old in s,old[:60]
    s=s.replace(old,new)
rep("""  }else if(definition.actualKey==='lppcSalary'){
   maximum=2000000;
   if(actual>4.7){earned=2000000;statusText='Đạt mức cao nhất'}
   else if(actual>4.3){earned=1800000;nextTarget=4.7;statusText='Đạt mức 1'}
   else{nextTarget=4.3}
  }else if(definition.actualKey==='teaGreenActual'){
   maximum=1000000;
   if(ratio>=1){earned=1000000;statusText='Đạt mức cao nhất'}
   else if(ratio>=.9){earned=800000;nextTarget=target;statusText='Đạt mức 90%'}
   else{nextTarget=target*.9}
  }else if(definition.actualKey==='homeyYellowActual'){
   maximum=800000;
   if(ratio>=1){earned=800000;statusText='Đạt mức cao nhất'}
   else if(ratio>=.9){earned=640000;nextTarget=target;statusText='Đạt mức 90%'}
   else{nextTarget=target*.9}
  }else{
   const config={actual:{threshold:1,pay:5600000},activeActual:{threshold:.8,pay:1040000},pcActual:{threshold:1,pay:2200000},pcOnActual:{threshold:1,pay:1500000}}[definition.actualKey]||{threshold:1,pay:0};""",
"""  }else if(definition.actualKey==='lppcSalary'){
   maximum=1500000;
   if(actual>4.7){earned=1500000;statusText='Đạt'}else{nextTarget=4.7}
  }else if(definition.actualKey==='teaGreenActual'){
   maximum=1200000;
   if(ratio>=1){earned=1200000;statusText='Đạt mức cao nhất'}
   else if(ratio>=.9){earned=960000;nextTarget=target;statusText='Đạt mức 90%'}
   else{nextTarget=target*.9}
  }else if(definition.actualKey==='homeyYellowActual'){
   maximum=1000000;
   if(ratio>=1){earned=1000000;statusText='Đạt mức cao nhất'}
   else if(ratio>=.9){earned=800000;nextTarget=target;statusText='Đạt mức 90%'}
   else{nextTarget=target*.9}
  }else{
   const config={actual:{threshold:1,pay:__PAY__},activeActual:{threshold:.8,pay:1000000},pcActual:{threshold:1,pay:1000000},pcOnActual:{threshold:1,pay:1000000}}[definition.actualKey]||{threshold:1,pay:0};""".replace('__PAY__',str(PAY)))
rep("""  else if(it.actualKey==='lppcSalary'){proj=projActual>4.7?2000000:projActual>4.3?1800000:0}
  else if(it.actualKey==='teaGreenActual'){proj=r>=1?1000000:r>=.9?800000:0}
  else if(it.actualKey==='homeyYellowActual'){proj=r>=1?800000:r>=.9?640000:0}
  else{const c={actual:[1,5600000],activeActual:[.8,1040000],pcActual:[1,2200000],pcOnActual:[1,1500000]}[it.actualKey]||[1,0];proj=r>=c[0]?c[1]:0}""",
"""  else if(it.actualKey==='lppcSalary'){proj=projActual>4.7?1500000:0}
  else if(it.actualKey==='teaGreenActual'){proj=r>=1?1200000:r>=.9?960000:0}
  else if(it.actualKey==='homeyYellowActual'){proj=r>=1?1000000:r>=.9?800000:0}
  else{const c={actual:[1,__PAY__],activeActual:[.8,1000000],pcActual:[1,1000000],pcOnActual:[1,1000000]}[it.actualKey]||[1,0];proj=r>=c[0]?c[1]:0}""".replace('__PAY__',str(PAY)))
# relabel12
a=s.index('window.relabel12=function');b=s.index('</script>',a);R_=s[a:b]
pairs=[("Tea365 lài vị chanh 450/500ml","Nước khoáng Vivant 490ml"),("Tea365 lài chanh","Vivant 490ml"),("Tea365 lài vị chanh","Vivant 490ml"),("ASO Trận Xanh • Coffee","ASO Trận Xanh • Nam Ngư"),("Coffee · Trận Xanh (≥ MOQ)","Nam Ngư · Trận Xanh (≥ MOQ)"),("Đã mua Coffee (Xanh)","Đã mua Nam Ngư (Xanh)"),("Thiếu Coffee","Thiếu Nam Ngư"),("Trận Xanh (Coffee ≥ MOQ)","Trận Xanh (Nam Ngư ≥ MOQ)"),("Quầy có Coffee đạt MOQ","Quầy có Nam Ngư đạt MOQ"),("Coffee ≥ MOQ","Nam Ngư ≥ MOQ"),("≥1 dòng Coffee","≥1 dòng Nam Ngư 500/750/900ml"),("ASO TRẬN XANH – COFFEE","ASO TRẬN XANH – NAM NGƯ"),("Trận Xanh (Coffee)","Trận Xanh (Nam Ngư)"),("KH mua Trận Xanh = số KH đạt ASO Coffee","KH mua Trận Xanh = số KH đạt ASO Nam Ngư"),('["Chanté Tết","Coffee"]','["Chanté Tết","Nam Ngư"]'),
 ('.replace(/\\bT11\\b/g,"T12")','.replace(/\\bT11\\b/g,"T1")'),('return m.replace("11","12")','return "Tháng 01/2027"'),('"THÁNG 12/2026"','"THÁNG 01/2027"'),("Chương trình T12:","Chương trình T1:")]
for x,y in pairs:R_=R_.replace(x,y)
s=s[:a]+R_+s[b:]
open(p,'w',encoding='utf8').write(s);print('rules ok',PAY)

s=open(p,encoding='utf8').read();cut=27000000;head,code=s[:cut],s[cut:]
for x,y in [('TRẬN XANH · Coffee ≥ MOQ','TRẬN XANH · Nam Ngư ≥ MOQ'),('quầy mua Coffee ≥ MOQ','quầy mua Nam Ngư ≥ MOQ'),('Trận Vàng: mỗi ĐDKD ≥18 ASO Tea365 lài chanh','Trận Vàng: mỗi ĐDKD ≥35 ASO Vivant 490ml'),('ASO Tea365 lài chanh ≥ ','ASO Vivant 490ml ≥ '),('mua Tea365 lài chanh 450/500ml đạt MOQ','mua Vivant 490ml đạt MOQ'),('Trận Vàng (ASO Tea365 lài chanh)','Trận Vàng (ASO Vivant 490ml)'),('Trận Vàng = quầy có Tea365 lài chanh đạt MOQ','Trận Vàng = quầy có Vivant 490ml đạt MOQ'),('TRẬN VÀNG · Tea365 lài chanh','TRẬN VÀNG · Vivant 490ml'),('pace=el[1]/el[2];','pace=(DATA&&DATA.meta&&DATA.meta.progress!=null)?DATA.meta.progress:el[1]/el[2];'),('ASO Trận Xanh • Focus Tết','ASO Trận Xanh • Nam Ngư'),('ASO Trận Vàng • Hạt nêm Chinsu','ASO Trận Vàng • Vivant 490ml')]:
    code=code.replace(x,y)
open(p,'w',encoding='utf8').write(head+code);print('labels ok')

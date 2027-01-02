import os
import re,json,sys
CT=sys.argv[1] if len(sys.argv)>1 else 'O'
p='/home/claude/phapnv-kpi-thang-09/index.html'
s=open(p,encoding='utf8').read()
# 1 remove generic Y27 + year blocks
for a,b in [('<style id="y27-css">','</style>'),('<script id="y27-data">','</script>'),('<script id="y27-ui">','</script>'),('<style id="year-css">','</style>'),('<script id="year-ui">','</script>')]:
    if a in s:
        i=s.index(a);j=s.index(b,i)+len(b);s=s[:i]+s[j:]
# 2 labels (skip the relabel-regex line)
out=[]
for ln in s.split('\n'):
    if 'replace(/Tháng 11' not in ln:
        ln=ln.replace('Tháng 12/2026','Tháng 01/2027').replace('THÁNG 12/2026','THÁNG 01/2027')
    out.append(ln)
s='\n'.join(out)
s=s.replace('MM()}/2026','MM()}/2027').replace('· T12/2026','· T1/2027').replace('ĐÃ BÁN T12','ĐÃ BÁN T1')
s=s.replace('"locked":true,"month":"2026-12"','"locked":false,"month":"2026-12"')
s=s.replace('"monthNumber":12,"locked":true','"monthNumber":12,"locked":false')
s=s.replace('window.MM=function(){var n=11;try{n=DATA.meta.monthNumber||11}catch(e){}return String(n).padStart(2,"0")}','window.MM=function(){return "01"}')
s=s.replace("THÁNG ${(D.meta&&D.meta.monthNumber)||\'\'}","THÁNG 1")
s=s.replace('"sourceFile":"T12_26_Tracking_KPI_9bf219.xlsx (bản chốt tháng 12, số liệu đến 31/12)"','"sourceFile":"T1_27_Tracking_KPI.xlsx (chỉ tiêu %s, chưa có đơn 2027)"'%CT)
s=s.replace('"snapshotNote":"Tháng 12 có đơn hàng ngày 01–31/12 (27/27 ngày công) — đã chốt."','"snapshotNote":"Tháng 01/2027: chưa có đơn hàng 2027 — số thực hiện = 0, sẽ tự nhảy khi nạp file mới."')
s=s.replace('"displayUpdated":"31/12/2026"','"displayUpdated":"02/01/2027"')
s=s.replace('{"meta":{"asOf":"31/12/2026","passed":27,"days":27,"m":12','{"meta":{"asOf":"02/01/2027","passed":0,"days":27,"m":1')
s=s.replace('KPI THÁNG T12','KPI THÁNG T1')
s=s.replace("M.monthNumber+'/2026 · DỮ LIỆU '","'1/2027 · DỮ LIỆU '")
s=s.replace('KPI THÁNG T1 • Team SS Pháp •','KPI THÁNG T1 • Tổng 2 team SS •')
s=s.replace("TEAM SS PHÁP · T'+'1/2027","'+(PHAP_TEAM&&TN[PHAP_TEAM]?TN[PHAP_TEAM].toUpperCase():'CẢ 2 TEAM SS')+' · T'+'1/2027")
# 3 year + chỉ tiêu selector
import os
ALL={'mtn':'Mục tiêu ngày','rv':'Báo cáo ngày','vt':'Báo cáo viếng thăm','fx':'Tracking 4 focus','game':'Quay game ớt','lt':'Lịch Tết – KH permanent','traffic':'Traffic','tgt':'So sánh chỉ tiêu mới – cũ','ton':'Tồn kho NPP'}
DONE=[x for x in os.environ.get('DONE','').split(',') if x]
STALE_JSON=json.dumps({k:v for k,v in ALL.items() if k not in DONE},ensure_ascii=False)
sel='''<script id="jan-ui">(function(){try{
var fb=document.getElementById('dashboardFilters');if(!fb)return;
var CT="%s",base=location.pathname.replace(/index\\.html$/,'').replace(/(ct-e|ct-he)\\/$/,'').replace(/(du|nam-2026)\\/$/,'');if(base.slice(-1)!=='/')base+='/';
var MP={O:'',HE:'ct-he/',E:'ct-e/'};
var TMAP={'':'all','Nguyễn Văn Pháp':'phap','Lê Ngọc Dự':'du'},TREV={all:'',phap:'Nguyễn Văn Pháp',du:'Lê Ngọc Dự'};
var st=document.createElement('style');st.textContent='.kseg{display:inline-flex;gap:2px;padding:4px;border-radius:14px;background:#e9eef9;box-shadow:inset 0 1px 2px rgba(20,40,110,.12)}.kseg button{border:0;background:transparent;color:#4a5a86;font:600 14px/1 system-ui,-apple-system,Segoe UI,sans-serif;padding:10px 16px;border-radius:10px;cursor:pointer;white-space:nowrap;transition:all .18s}.kseg button:hover{color:#1d3aa0;background:rgba(255,255,255,.6)}.kseg button.on{background:linear-gradient(135deg,#2a56d6,#1c3fa8);color:#fff;box-shadow:0 2px 8px rgba(28,63,168,.35)}.kseg.tm button.on{background:linear-gradient(135deg,#12a36a,#0b7a4d);box-shadow:0 2px 8px rgba(11,122,77,.35)}.kseg .n{font-style:normal;font-weight:500;opacity:.75;margin-left:6px;font-size:12px;display:inline}#dashboardFilters .month-filter{flex:none}';document.head.appendChild(st);
function mk(t,h){var l=document.createElement('label');l.className='month-filter';l.innerHTML='<span>'+t+'</span>'+h;return l}
var y=mk('Năm','<select id="yearFilter"><option value="2027">2027</option><option value="2026">2026 • Dữ liệu tĩnh</option></select>');
var c=mk('Chỉ tiêu','<div class="kseg" id="ctSeg"></div>');
var t=mk('Team SS','<div class="kseg tm" id="tmSeg"></div>');
[c,t].forEach(function(x){['width:auto','min-width:max-content','max-width:none','flex:none','overflow:visible'].forEach(function(q){var z=q.split(':');x.style.setProperty(z[0],z[1],'important')});x.style.marginRight='18px';var sp=x.querySelector('.kseg');sp.style.setProperty('display','inline-flex','important');sp.style.flexDirection='row'});
fb.insertBefore(c,fb.firstChild);fb.insertBefore(t,fb.firstChild);fb.insertBefore(y,fb.firstChild);
var ys=y.querySelector('select');ys.value='2027';
ys.onchange=function(){if(ys.value==='2026')location.href=base+'nam-2026/'+location.search};
function curT(){return TMAP[typeof PHAP_TEAM==='string'?PHAP_TEAM:'']||'all'}
var seg=c.querySelector('#ctSeg'),tseg=t.querySelector('#tmSeg');
['E','HE','O'].forEach(function(k){var b=document.createElement('button');b.type='button';b.textContent=k;if(k===CT)b.className='on';b.onclick=function(){if(k!==CT)location.href=base+MP[k]+location.search+'#t='+curT()};seg.appendChild(b)});
var TB={};
[['all','Cả 2 team','32'],['phap','SS Pháp','15'],['du','SS Dự','17']].forEach(function(p){var b=document.createElement('button');b.type='button';b.innerHTML=p[1]+'<i class="n">'+p[2]+'</i>';b.onclick=function(){window.setTeam(TREV[p[0]])};TB[p[0]]=b;tseg.appendChild(b)});
window.setTeam=function(tn){try{PHAP_TEAM=tn;state.team=tn;state.rep='';V11.team=tn;V11.rep='';var k=TMAP[tn]||'all';for(var q in TB)TB[q].className=(q===k?'on':'');try{history.replaceState(null,'',location.pathname+location.search+'#t='+k)}catch(e){}window.render()}catch(e){console.log('setTeam',e)}};
(function(){var m=/#t=(all|phap|du)/.exec(location.hash||''),k=m?m[1]:'all';for(var q in TB)TB[q].className=(q===k?'on':'');if(k!=='all')setTimeout(function(){window.setTeam(TREV[k])},0)})();

__KX__
var ST=__ST__;
function stale(){try{var v=state.view;if(!ST[v])return;var c=document.getElementById('content');if(!c)return;
[].slice.call(c.children).forEach(function(x){if(!x.classList||!x.classList.contains('grp-tabs'))x.remove()});
var d=document.createElement('div');d.className='jan-empty';d.style.cssText='margin:24px;padding:28px;border-radius:16px;background:#fff8e6;border:1px solid #f0d58a;color:#5b4300;font:15px/1.6 system-ui';
d.innerHTML='<h2 style="margin:0 0 8px">'+ST[v]+' · Tháng 01/2027</h2><p style="margin:0">Tab này là chương trình / kế hoạch riêng của tháng 12/2026 (đã kết thúc) và file Tracking T1/2027 chưa có nội dung tương ứng. Số tháng 12 không được giữ lại ở đây để tránh nhầm. Khi file T1 có thêm chương trình này, em sẽ nạp và tab sẽ hiện đúng như tháng 12.</p>';c.appendChild(d)}catch(e){}}
var o=window.render;if(typeof o==='function'){window.render=function(){var r=o.apply(this,arguments);stale();kxRender();return r};try{window.render()}catch(e){}}
}catch(e){}})()</script>'''%CT
sel=sel.replace('__KX__',open('/tmp/w/kx.js',encoding='utf8').read()).replace('__ST__',STALE_JSON)
i=s.rindex('</body>');s=s[:i]+sel+s[i:]
m=re.search(r'var B="(\d+)"',s);nb=os.environ.get('BUILD') or str(int(m.group(1))+1);s=s.replace(m.group(0),'var B="%s"'%nb)
open(p,'w',encoding='utf8').write(s);open('/home/claude/phapnv-kpi-thang-09/version.json','w').write(json.dumps({"build":nb}));print('patched',nb,len(s)/1e6)

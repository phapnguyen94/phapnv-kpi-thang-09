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
# 3 year + chỉ tiêu selector
import os
ALL={'mtn':'Mục tiêu ngày','rv':'Báo cáo ngày','vt':'Báo cáo viếng thăm','fx':'Tracking 4 focus','game':'Quay game ớt','lt':'Lịch Tết – KH permanent','traffic':'Traffic','tgt':'So sánh chỉ tiêu mới – cũ','ton':'Tồn kho NPP'}
DONE=[x for x in os.environ.get('DONE','').split(',') if x]
STALE_JSON=json.dumps({k:v for k,v in ALL.items() if k not in DONE},ensure_ascii=False)
sel='''<script id="jan-ui">(function(){try{
var fb=document.getElementById('dashboardFilters');if(!fb)return;
var CT="%s",TM="__TM__",base=location.pathname.replace(/index\\.html$/,'').replace(/(ct-e|ct-he)\\/$/,'').replace(/(du|nam-2026)\\/$/,'');if(base.slice(-1)!=='/')base+='/';
function mk(t,h){var l=document.createElement('label');l.className='month-filter';l.innerHTML='<span>'+t+'</span>'+h;return l}
var y=mk('Năm','<select id="yearFilter"><option value="2027">2027</option><option value="2026">2026 • Dữ liệu tĩnh</option></select>');
var c=mk('Chỉ tiêu','<span id="ctSeg" style="display:inline-flex;gap:6px"></span>');
fb.insertBefore(c,fb.firstChild);fb.insertBefore(y,fb.firstChild);
var ys=y.querySelector('select');ys.value='2027';
ys.onchange=function(){if(ys.value==='2026')location.href=base+'nam-2026/'+location.search};
var MP={O:'',HE:'ct-he/',E:'ct-e/'},seg=c.querySelector('#ctSeg');
['E','HE','O'].forEach(function(k){var b=document.createElement('button');b.type='button';b.textContent=k;b.style.cssText='min-width:54px;padding:12px 16px;border-radius:12px;border:2px solid #2347b8;font:700 15px system-ui;cursor:pointer;'+(k===CT?'background:#2347b8;color:#fff':'background:#fff;color:#2347b8');b.onclick=function(){if(k!==CT)location.href=base+(TM==='du'?'du/':'')+MP[k]+location.search};seg.appendChild(b)});
var t=mk('Team','<span id="tmSeg" style="display:inline-flex;gap:6px"></span>');t.style.minWidth='250px';t.style.flex='none';var ts=t.querySelector('#tmSeg');ts.style.cssText='flex-direction:row;flex-wrap:nowrap;gap:6px';ts.style.setProperty('display','flex','important');fb.insertBefore(t,fb.firstChild);
[['phap','SS Pháp',''],['du','SS Dự','du/']].forEach(function(p){var b=document.createElement('button');b.type='button';b.textContent=p[1];b.style.cssText='white-space:nowrap;width:auto;flex:none;padding:12px 16px;border-radius:12px;border:2px solid #0f7a4a;font:700 15px system-ui;cursor:pointer;'+(p[0]===TM?'background:#0f7a4a;color:#fff':'background:#fff;color:#0f7a4a');b.onclick=function(){if(p[0]!==TM)location.href=base+p[2]+MP[CT]+location.search};t.querySelector('#tmSeg').appendChild(b)});

var ST=__ST__;
function stale(){try{var v=state.view;if(!ST[v])return;var c=document.getElementById('content');if(!c)return;
[].slice.call(c.children).forEach(function(x){if(!x.classList||!x.classList.contains('grp-tabs'))x.remove()});
var d=document.createElement('div');d.className='jan-empty';d.style.cssText='margin:24px;padding:28px;border-radius:16px;background:#fff8e6;border:1px solid #f0d58a;color:#5b4300;font:15px/1.6 system-ui';
d.innerHTML='<h2 style="margin:0 0 8px">'+ST[v]+' · Tháng 01/2027</h2><p style="margin:0">Tab này là chương trình / kế hoạch riêng của tháng 12/2026 (đã kết thúc) và file Tracking T1/2027 chưa có nội dung tương ứng. Số tháng 12 không được giữ lại ở đây để tránh nhầm. Khi file T1 có thêm chương trình này, em sẽ nạp và tab sẽ hiện đúng như tháng 12.</p>';c.appendChild(d)}catch(e){}}
var o=window.render;if(typeof o==='function'){window.render=function(){var r=o.apply(this,arguments);stale();return r};try{window.render()}catch(e){}}
}catch(e){}})()</script>'''%CT
sel=sel.replace('__ST__',STALE_JSON).replace('__TM__','du' if os.environ.get('TEAMDU') else 'phap')
i=s.rindex('</body>');s=s[:i]+sel+s[i:]
m=re.search(r'var B="(\d+)"',s);nb=os.environ.get('BUILD') or str(int(m.group(1))+1);s=s.replace(m.group(0),'var B="%s"'%nb)
open(p,'w',encoding='utf8').write(s);open('/home/claude/phapnv-kpi-thang-09/version.json','w').write(json.dumps({"build":nb}));print('patched',nb,len(s)/1e6)

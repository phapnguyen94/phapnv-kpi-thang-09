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
s=s.replace('"locked":true,"month":"2026-12"','"locked":false,"month":"2026-12"')
s=s.replace('"monthNumber":12,"locked":true','"monthNumber":1,"locked":false')
s=s.replace('"sourceFile":"T12_26_Tracking_KPI_9bf219.xlsx (bản chốt tháng 12, số liệu đến 31/12)"','"sourceFile":"T1_27_Tracking_KPI.xlsx (chỉ tiêu %s, chưa có đơn 2027)"'%CT)
s=s.replace('"snapshotNote":"Tháng 12 có đơn hàng ngày 01–31/12 (27/27 ngày công) — đã chốt."','"snapshotNote":"Tháng 01/2027: chưa có đơn hàng 2027 — số thực hiện = 0, sẽ tự nhảy khi nạp file mới."')
s=s.replace('"displayUpdated":"31/12/2026"','"displayUpdated":"02/01/2027"')
# 3 year + chỉ tiêu selector
sel='''<script id="jan-ui">(function(){try{
var fb=document.getElementById('dashboardFilters');if(!fb)return;
var CT="%s",base=location.pathname.replace(/(nam-2026|ct-e|ct-he)\\/(index\\.html)?$/,'').replace(/index\\.html$/,'');if(base.slice(-1)!=='/')base+='/';
function mk(t,h){var l=document.createElement('label');l.className='month-filter';l.innerHTML='<span>'+t+'</span>'+h;return l}
var y=mk('Năm','<select id="yearFilter"><option value="2027">2027</option><option value="2026">2026 • Dữ liệu tĩnh</option></select>');
var c=mk('Chỉ tiêu','<select id="ctFilter"><option value="O">O</option><option value="HE">HE</option><option value="E">E</option></select>');
fb.insertBefore(c,fb.firstChild);fb.insertBefore(y,fb.firstChild);
var ys=y.querySelector('select'),cs=c.querySelector('select');ys.value='2027';cs.value=CT;
ys.onchange=function(){if(ys.value==='2026')location.href=base+'nam-2026/'+location.search};
cs.onchange=function(){var m={O:'',HE:'ct-he/',E:'ct-e/'};location.href=base+m[cs.value]+location.search};

var ST={mtn:'Mục tiêu ngày',rv:'Báo cáo ngày',vt:'Báo cáo viếng thăm',fx:'Tracking 4 focus',game:'Quay game ớt',lt:'Lịch Tết – KH permanent',traffic:'Traffic',tgt:'So sánh chỉ tiêu mới – cũ',ton:'Tồn kho NPP'};
function stale(){try{var v=state.view;if(!ST[v])return;var c=document.getElementById('content');if(!c)return;
[].slice.call(c.children).forEach(function(x){if(!x.classList||!x.classList.contains('grp-tabs'))x.remove()});
var d=document.createElement('div');d.className='jan-empty';d.style.cssText='margin:24px;padding:28px;border-radius:16px;background:#fff8e6;border:1px solid #f0d58a;color:#5b4300;font:15px/1.6 system-ui';
d.innerHTML='<h2 style="margin:0 0 8px">'+ST[v]+' · Tháng 01/2027</h2><p style="margin:0">Chưa có dữ liệu T1/2027 cho tab này (file Tracking T1 chưa có đơn hàng 2027'+(v==='ton'?', chưa có file tồn kho mới':'')+'). Số tháng 12/2026 không được giữ lại ở đây để tránh nhầm. Khi nạp file có đơn 2027, tab sẽ tự cập nhật.</p>';c.appendChild(d)}catch(e){}}
var o=window.render;if(typeof o==='function'){window.render=function(){var r=o.apply(this,arguments);stale();return r};try{window.render()}catch(e){}}
}catch(e){}})()</script>'''%CT
i=s.rindex('</body>');s=s[:i]+sel+s[i:]
m=re.search(r'var B="(\d+)"',s);nb=str(int(m.group(1))+1);s=s.replace(m.group(0),'var B="%s"'%nb)
open(p,'w',encoding='utf8').write(s);open('/home/claude/phapnv-kpi-thang-09/version.json','w').write(json.dumps({"build":nb}));print('patched',nb,len(s)/1e6)

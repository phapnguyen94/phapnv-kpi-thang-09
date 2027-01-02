import json,re,sys
P='/home/claude/phapnv-kpi-thang-09/index.html'
s=open(P,encoding='utf8').read()
Y=open('/tmp/w/y27.json',encoding='utf8').read()
blk='<script id="y27-data">window.Y27='+Y+';</script>\n'
if '<script id="y27-data">' in s:
    i=s.index('<script id="y27-data">');j=s.index('</script>',i)+len('</script>\n')
    s=s[:i]+blk+s[j:]
else:
    ui=open('/tmp/w/y27_ui.html',encoding='utf8').read()
    k=s.index('<style id="year-css">')
    s=s[:k]+blk+ui+s[k:]
    # patch year-ui
    def rep(a,b):
        global s
        assert s.count(a)==1,a;s=s.replace(a,b)
    rep("Y=+(q||localStorage.getItem(LS)||2026)","Y=+(q||localStorage.getItem(LS)||2027)")
    rep("for(var i=1;i<=12;i++){var k='2027-'+('0'+i).slice(-2);o+='<option value=\"'+k+'\">Tháng '+('0'+i).slice(-2)+'/2027 • chưa có dữ liệu</option>'}",
        "for(var i=1;i<=12;i++){var k='2027-'+('0'+i).slice(-2),hd=window.Y27&&window.Y27.meta.month===k;o+='<option value=\"'+k+'\">Tháng '+('0'+i).slice(-2)+'/2027 • '+(hd?'đang theo dõi':'chưa có dữ liệu')+'</option>'}")
    rep("var d=document.createElement('div');d.className='yr27';",
        "var g=function(id,x){var e=document.getElementById(id);if(e)e.textContent=x};\n if(window.__y27&&window.Y27&&m27===Y27.meta.month&&window.__y27(v,m27,c)){mf.value=m27;g('periodLabel',Y27.meta.label);g('updatedDate','Cập nhật '+Y27.meta.updated);g('pageTitle',t);document.title='Dashboard KPI • '+Y27.meta.label;var h0=document.getElementById('hdrSub');if(h0)h0.textContent='NPP TÂM HẠNH · T'+mm+'/2027 · DỮ LIỆU '+Y27.meta.updated;var rd0=document.getElementById('reportIndex');if(rd0)rd0.innerHTML='';return}\n var d=document.createElement('div');d.className='yr27';")
    rep("var g=function(id,x){var e=document.getElementById(id);if(e)e.textContent=x};\n var h=","var h=") if False else None
m=re.search(r'var B="(\d+)"',s);nb=str(int(m.group(1))+1);s=s.replace(m.group(0),'var B="%s"'%nb)
open(P,'w',encoding='utf8').write(s);open('/home/claude/phapnv-kpi-thang-09/version.json','w').write(json.dumps({"build":nb}));print('ok',nb)

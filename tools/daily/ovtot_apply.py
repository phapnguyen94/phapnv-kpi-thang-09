import sys,json,re,collections
sys.path.insert(0,'/tmp/w')
from rv_def import *
UP=int(sys.argv[1])
p='/home/claude/phapnv-kpi-thang-09/index.html';s=open(p,encoding='utf8').read();dec=json.JSONDecoder()
k='window.T12_DATA=';i=s.index(k)+len(k);T,e=dec.raw_decode(s[i:])
mcp={c['c'] for c in T['cust']}
O=collections.defaultdict(set);K=collections.defaultdict(set)
for r in dt:
    if str(r[13])[3:5]!='12' or r[37]!='N' or int(str(r[13])[:2])>UP:continue
    O[r[3]].add(r[6])
    if str(r[16]) in mcp and f(r[32])>0:K[r[3]].add(str(r[16]))
for rep,v in T['ov'].items():v['tord']=len(O[rep]);v['tkh']=len(K[rep])
print(sum(v['tkh'] for v in T['ov'].values()),sum(v['tord'] for v in T['ov'].values()))
s=s[:i]+json.dumps(T,ensure_ascii=False,separators=(',',':'))+s[i+e:]
old="const tot=Object.values(T).reduce((a,s)=>{for(let i=0;i<5;i++)a[i]+=s.t[i];return a},[0,0,0,0,0]);\n return `<div class=\"tools\"><button class=\"btn\" data-v-ovall=\"1\">"
pass
if old in s:s=s.replace(old,"const tot=Object.values(T).reduce((a,s)=>{for(let i=0;i<5;i++)a[i]+=s.t[i];return a},[0,0,0,0,0]);const OV=window.T11_DATA.ov;tot[2]=R.reduce((a,r)=>a+((OV[r]||{}).tkh||0),0);tot[4]=R.reduce((a,r)=>a+((OV[r]||{}).tord||0),0);\n return `<div class=\"tools\"><button class=\"btn\" data-v-ovall=\"1\">")
s=s.replace("Thực hiện: doanh số trước chiết khấu đơn 30/11. KH đã lấy hàng = số KH MCP có đơn của ngành/nhóm hàng;","Thực hiện: doanh số trước chiết khấu (cùng gốc với sheet KPI THÁNG), không tính hàng KM. KH đã lấy hàng = số KH MCP có đơn của ngành/nhóm hàng (dòng TỔNG = số KH có đơn, không cộng trùng giữa các ngành);")
m=re.search(r'var B="(\d+)"',s);nb=str(int(m.group(1))+1);s=s.replace(m.group(0),'var B="%s"'%nb)
open(p,'w',encoding='utf8').write(s);open('/home/claude/phapnv-kpi-thang-09/version.json','w').write(json.dumps({"build":nb}));print(nb)

import sys,json,re,collections
sys.path.insert(0,'/tmp/w')
from ton_build import *
PP='/home/claude/phapnv-kpi-thang-09/index.html'
s=open(PP,encoding='utf8').read();dec=json.JSONDecoder()
i=s.index('TON_DATA=')+9;old,e=dec.raw_decode(s[i:])
ts,rows=build('*BaoCaoTonKhoNPP_20261229071206.xlsx','*DanhSachChiTietDonHang_-_2026-12-29T071212.939.xlsx',old)
P,info=pending('*DanhSachChiTietDonHang_-_2026-12-29T071212.939.xlsx')
# giữ dòng 'moi' cũ
oldrows=old['rows'];have={r['ma'] for r in rows}
moi=[r for r in oldrows if r.get('g')=='moi' and r['ma'] not in have]
print('ts',ts,'file rows',len(rows),'moi giữ',len(moi),'đơn chờ',info)
rows=rows+[dict(r) for r in moi]
have={r['ma'] for r in rows}
byma={r['ma']:r for r in rows};oldby={r['ma']:r for r in old['rows']}
for ma,p in P.items():
    if ma in have:continue
    if ma in oldby:r=dict(oldby[ma])
    else:
        tpl=dict(byma['03OS00014'] if ma=='03OS00019' else byma['97KM04261'])
        r=tpl;r.update(ma=ma,ten=p['n'],est=1)
        if ma=='03OS00019':r['quy']=12.0
    r.update(tong=0,tien=0.0,chan=0.0,le=0.0)
    rows.append(r);print('thêm dòng',ma,r['ten'],r.get('gia'),r.get('est'))
for r in rows:
    if r['ma']=='02XX00215' and not r['gia']:r.update(gia=75600.0,quy=4.0,est=1)
_sib={'02OM':'02OM00770','03OT':None,'02XX':'02XX00312'}
_by={r['ma']:r for r in rows}
for r in rows:
    if r['g']=='posm' and not r['ma'].startswith('97'):
        pre=r['ma'][:4]
        sb=[x for x in rows if x['g']=='sku' and x['ma'].startswith(pre) and x['ma']!=r['ma']]
        sb=_by.get(_sib.get(pre) or '') or (sb[0] if sb else None)
        if sb:
            r.update(g='sku',nganh=sb['nganh'],dvc=sb['dvc'],dvl=sb['dvl'])
            if r['ma']=='02OM00968':r['dvl']='Ly'
            print('đưa về hàng bán',r['ma'],sb['nganh'],sb['dvc'],r['dvl'])
for r in rows:
    if r['ma']=='02OM00968':r['dvl']='Ly'
_fix={'02OM00381':(7700.0,30.0),'08CF00897':(37100.0,32.0),'03OT00364':(28500.0,12.0)}
for r in rows:
    if r['ma'] in _fix and not r['gia']:r.update(gia=_fix[r['ma']][0],quy=_fix[r['ma']][1],est=1)
new=apply(rows,P,old)
print('mã chờ ko có trong tồn:',new)
print('tiền tồn',round(sum(r['tien'] for r in rows)/1e6,1),'đang về',round(sum(r['dvt'] for r in rows)/1e6,1))
# so sánh giá/ghi chú
miss=[r['ma'] for r in rows if r['gia'] in(0,None,'') and r['tong']]
print('thiếu giá:',miss)
old2=dict(old);old2['ts']=ts;old2['rows']=rows;old2['dvinfo']={**info,'file':'DanhSachChiTietDonHang','at':'29/12 07:12'}
if len(sys.argv)>1:
    s=s[:i]+json.dumps(old2,ensure_ascii=False,separators=(',',':'))+s[i+e:]
    m=re.search(r'var B="(\d+)"',s);nb=str(int(m.group(1))+1);s=s.replace(m.group(0),'var B="%s"'%nb)
    open(PP,'w',encoding='utf8').write(s);open('/home/claude/phapnv-kpi-thang-09/version.json','w').write(json.dumps({"build":nb}));print(nb)

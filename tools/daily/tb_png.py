import json,html,csv,collections
s=open('/home/claude/phapnv-kpi-thang-09/index.html',encoding='utf8').read();dec=json.JSONDecoder()
T=dec.raw_decode(s[s.index('window.T12_DATA=')+16:])[0];d=T['dp']
d=[x for x in d if x['prog']!='TBTN Đại sứ Tết Masan']
R=lambda v:round(v/1000.0)*1000
for x in d:x['thr']=R(x['th'])
low=lambda x:x['el'] and x['thr']<x['tgt']
A=[x for x in d if not x['six'] and low(x)]
B=[x for x in d if x['six'] and low(x)]
by=collections.defaultdict(list);by2=collections.defaultdict(list)
for x in A:by[x['rep']].append(x)
for x in B:by2[x['rep']].append(x)
e=html.escape;M=lambda v:f'{round(v/1000)*1000:,.0f}'.replace(',','.')+'đ'
rows=[['Nhóm','ĐDKD','Mã KH','Tên KH','Địa chỉ','Ngày ghé','Chương trình','Mức','Bộ đã chụp','Bộ duyệt','Thiếu bộ (đủ 6)','Chỉ tiêu DS','Thực hiện DS (làm tròn nghìn)','Thiếu DS']]
reps=sorted(set(by)|set(by2),key=lambda r:-(len(by[r])+len(by2[r])))
for rep in reps:
    L=sorted(by[rep],key=lambda x:x['tgt']-x['thr']);L2=sorted(by2[rep],key=lambda x:x['tgt']-x['thr'])
    sd=sum(x['tgt']-x['thr'] for x in L);sd2=sum(x['tgt']-x['thr'] for x in L2);body=''
    body+=f'<div class=sec><b>NHÓM 1 · CHƯA ĐẠT CẢ HÌNH LẪN DOANH SỐ</b><span>{len(L)} suất · thiếu {sd/1e6:.1f}tr</span></div>' if L else '<div class=sec><b>NHÓM 1 · CHƯA ĐẠT CẢ HÌNH LẪN DOANH SỐ</b><span>không có</span></div>'
    for grp,LL in((1,L),(2,L2)):
      if grp==2:body+=f'<div class=sec s2><b>NHÓM 2 · ĐÃ ĐẠT HÌNH, CHƯA ĐẠT TÍCH LŨY DOANH SỐ</b><span>{len(L2)} suất · thiếu {sd2/1e6:.1f}tr</span></div>' if L2 else '<div class=sec s2><b>NHÓM 2 · ĐÃ ĐẠT HÌNH, CHƯA ĐẠT TÍCH LŨY DOANH SỐ</b><span>không có</span></div>'
      for i,x in enumerate(LL,1):
        tb=max(0,6-int(x['ok']));td=x['tgt']-x['thr'];pc=min(100,x['thr']/x['tgt']*100)
        st='Chưa chụp' if x['cap']<=0 else f'Đã chụp {int(x["cap"])} bộ · duyệt {int(x["ok"])}'
        body+=f'''<div class=r><div class=n>{i}</div><div class=m><div class=nm>{e(x["n"])} <small>#{e(str(x["c"]))}</small></div><div class=ad>{e(x["addr"])} · ghé {e(x["visit"])}</div><div class=pg>{e(x["prog"])} · {e(x["lvl"])}</div>
<div class=bx><div class=bl><span class=lb>HÌNH</span>{('<b class=gr>ĐẠT · '+str(int(x["ok"]))+' bộ duyệt</b>') if grp==2 else '<b class=rd>thiếu '+str(tb)+' bộ duyệt</b>'}<em>{st}</em></div><div class=bl><span class=lb>DOANH SỐ</span><b class=rd>thiếu {M(td)}</b><em>{M(x["thr"])} / {M(x["tgt"])}</em><div class=bar><i style="width:{pc:.0f}%"></i></div></div></div></div></div>'''
        rows.append(['1 · Chưa đạt cả hình + DS' if grp==1 else '2 · Đạt hình, chưa đạt DS tích lũy',rep,x['c'],x['n'],x['addr'],x['visit'],x['prog'],x['lvl'],int(x['cap']),int(x['ok']),tb,x['tgt'],x['thr'],td])
    h=f'''<!doctype html><meta charset=utf8><style>
body{{margin:0;width:720px;background:#f3f4f8;font-family:Roboto,Arial,sans-serif;color:#111}}
.h{{background:linear-gradient(135deg,#1e3a8a,#7c3aed);color:#fff;padding:26px 24px 22px}}
.h .s{{font-size:13px;opacity:.85;letter-spacing:.5px}}.h h1{{margin:6px 0 2px;font-size:30px}}.h .d{{font-size:15px;opacity:.9}}
.k{{display:flex;gap:12px;margin-top:16px}}.k div{{flex:1;min-width:0;background:rgba(255,255,255,.18);border-radius:12px;padding:10px 14px}}.k b{{display:block;font-size:30px}}.k span{{font-size:13px}}
.r{{display:flex;gap:12px;background:#fff;margin:10px 14px;padding:14px;border-radius:14px;box-shadow:0 1px 3px #0002}}
.n{{width:30px;height:30px;border-radius:50%;background:#ede9fe;color:#5b21b6;font-weight:700;display:flex;align-items:center;justify-content:center;font-size:14px;flex:none}}
.m{{flex:1;min-width:0}}.nm{{font-weight:700;font-size:18px}}.nm small{{color:#888;font-weight:400;font-size:12px}}.ad{{font-size:13px;color:#555;margin:2px 0}}.pg{{font-size:12.5px;color:#5b21b6;font-weight:600;margin-bottom:8px}}
.bx{{display:flex;gap:8px}}.bl{{flex:1;background:#f8fafc;border-radius:10px;padding:8px 10px}}.lb{{font-size:10.5px;color:#64748b;font-weight:700;letter-spacing:.6px;display:block}}
.bl b{{display:block;font-size:15px;margin:2px 0}}.rd{{color:#dc2626}}.bl em{{font-style:normal;font-size:12px;color:#475569;display:block}}
.bar{{height:6px;background:#e2e8f0;border-radius:3px;margin-top:6px}}.bar i{{display:block;height:6px;background:#7c3aed;border-radius:3px}}
.sec{{margin:16px 14px 4px;padding:10px 14px;border-radius:10px;background:#dc2626;color:#fff;display:flex;justify-content:space-between;font-size:13px;align-items:center}}.sec.s2{{background:#d97706}}.sec span{{opacity:.95}}.gr{{color:#16a34a}}.f{{padding:10px 20px 24px;font-size:12px;color:#666}}</style>
<div class=h><div class=s>TRƯNG BÀY T12 · NPP TÂM HẠNH · TEAM SS PHÁP</div><h1>{e(rep)}</h1><div class=d>KH chưa đạt hình / doanh số tích lũy · đến 24/12/2026</div>
<div class=k><div><b>{len(L)}</b><span>chưa đạt cả hình + DS</span></div><div><b>{len(L2)}</b><span>chưa đạt DS (đã đủ hình)</span></div><div><b>{(sd+sd2)/1e6:.1f}tr</b><span>DS còn thiếu</span></div></div></div>
{body}<div class=f>Chưa đạt hình = dưới 6 bộ ảnh được duyệt. Chưa đạt doanh số = thực hiện tích lũy T12 (làm tròn đến hàng nghìn) thấp hơn chỉ tiêu của chương trình/mức. Không gồm chương trình TBTN Đại sứ Tết Masan. Mỗi nhóm sắp theo doanh số còn thiếu ít nhất lên đầu: chốt các suất này trước.</div>'''
    open(f'tb_out/{rep}.html','w').write(h)
csv.writer(open('tb_out/DanhSach_TrungBay_chua_dat_hinh_va_DS.csv','w',encoding='utf-8-sig',newline='')).writerows(rows)
print(len(reps),len(A),len(B),sum(x['tgt']-x['thr'] for x in A+B)/1e6)

import json,html,csv,collections
s=open('/home/claude/phapnv-kpi-thang-09/index.html',encoding='utf8').read();dec=json.JSONDecoder()
T=dec.raw_decode(s[s.index('window.T12_DATA=')+16:])[0];d=T['dp']
d=[x for x in d if not x['prog'].startswith('TBTN Đại sứ Tết')]
R=lambda v:round(v/1000.0)*1000
for x in d:x['thr']=R(x['th']);x['tg']=R(x['tgt'])
low=lambda x:x['el'] and x['thr']<x['tg']
G1=collections.defaultdict(list);G2=collections.defaultdict(list)
for x in d:
    if low(x):(G2 if x['six'] else G1)[x['rep']].append(x)
e=html.escape;M=lambda v:f'{R(v):,.0f}'.replace(',','.')
rows=[['Nhóm','ĐDKD','Mã KH','Tên KH','Địa chỉ','Ngày ghé','Chương trình','Mức','Bộ chụp','Bộ duyệt','Thiếu bộ (đủ 6)','Chỉ tiêu DS (đ)','Thực hiện DS (đ)','Thiếu DS (đ)']]
reps=sorted(set(x['rep'] for x in d),key=lambda r:-(len(G1[r])+len(G2[r])))
CSS='''body{margin:0;width:720px;background:#eef1f7;font-family:Roboto,Arial,sans-serif;color:#0f172a}
.h{background:radial-gradient(circle at 90% 0,#7c3aed 0,#312e81 45%,#0f172a 100%);color:#fff;padding:28px 24px 24px;border-radius:0 0 28px 28px}
.eb{font-size:12px;letter-spacing:1.4px;opacity:.75;font-weight:500}.h h1{margin:8px 0 4px;font-size:32px;font-weight:800}.sub{font-size:14px;opacity:.8}
.st{display:flex;gap:10px;margin-top:18px}.st div{flex:1;border-radius:14px;padding:12px 14px;background:rgba(255,255,255,.12);border:1px solid rgba(255,255,255,.18)}
.st b{display:block;font-size:28px;font-weight:800;line-height:1.1}.st span{font-size:11.5px;opacity:.8}
.sec{display:flex;align-items:center;justify-content:space-between;margin:22px 16px 6px;font-weight:800;font-size:13.5px;letter-spacing:.3px}
.sec i{font-style:normal;color:#fff;border-radius:20px;padding:5px 12px;font-size:12px}.sec .a{background:#dc2626}.sec .b{background:#d97706}
.sec small{display:block;font-weight:500;color:#64748b;font-size:11.5px;letter-spacing:0}
.r{position:relative;display:flex;gap:12px;background:#fff;margin:10px 14px;padding:14px 14px 14px 20px;border-radius:16px;box-shadow:0 2px 8px rgba(15,23,42,.07);overflow:hidden}
.r:before{content:"";position:absolute;left:0;top:0;bottom:0;width:6px}.r.a:before{background:#dc2626}.r.b:before{background:#f59e0b}
.n{width:30px;height:30px;border-radius:10px;background:#eef2ff;color:#4338ca;font-weight:800;display:flex;align-items:center;justify-content:center;font-size:14px;flex:none}
.m{flex:1;min-width:0}.nm{font-weight:800;font-size:18.5px}.nm small{color:#94a3b8;font-weight:500;font-size:12px}
.ad{font-size:12.5px;color:#64748b;margin:2px 0 7px}.tg{display:flex;gap:6px;flex-wrap:wrap;margin-bottom:9px}
.tg span{font-size:11.5px;font-weight:700;border-radius:7px;padding:3px 9px}.p1{background:#ede9fe;color:#5b21b6}.p2{background:#f1f5f9;color:#475569}.p3{background:#e0f2fe;color:#075985}
.bx{display:flex;gap:8px}.bl{flex:1;border-radius:12px;padding:9px 11px;background:#f8fafc}
.lb{font-size:10px;color:#64748b;font-weight:800;letter-spacing:.8px}.v{font-size:16px;font-weight:800;margin:2px 0}.rd{color:#dc2626}.gr{color:#16a34a}
.bl em{font-style:normal;font-size:11.5px;color:#64748b;display:block}.bar{height:7px;background:#e2e8f0;border-radius:4px;margin-top:7px;overflow:hidden}.bar i{display:block;height:7px;background:linear-gradient(90deg,#7c3aed,#6366f1)}
.emp{margin:8px 14px;padding:14px;border-radius:14px;background:#f0fdf4;color:#15803d;font-weight:700;font-size:13px;text-align:center}
.f{padding:14px 22px 26px;font-size:11.5px;color:#64748b;line-height:1.5}'''
def card(i,x,grp):
    tb=max(0,6-int(x['ok']));td=x['tg']-x['thr'];pc=min(100,x['thr']/x['tg']*100)
    st='Chưa chụp' if x['cap']<=0 else f'Chụp {int(x["cap"])} bộ · duyệt {int(x["ok"])}'
    hv=f'<div class="v gr">ĐẠT ✓</div><em>{int(x["ok"])} bộ duyệt</em>' if grp==2 else f'<div class="v rd">thiếu {tb} bộ</div><em>{st}</em>'
    return f'''<div class="r {'b' if grp==2 else 'a'}"><div class=n>{i}</div><div class=m><div class=nm>{e(x["n"])} <small>#{e(str(x["c"]))}</small></div><div class=ad>{e(x["addr"])}</div>
<div class=tg><span class=p1>{e(x["prog"])}</span><span class=p2>{e(x["lvl"])}</span><span class=p3>Ghé {e(x["visit"])}</span></div>
<div class=bx><div class=bl><div class=lb>HÌNH ẢNH</div>{hv}</div><div class=bl><div class=lb>DOANH SỐ TÍCH LŨY</div><div class="v rd">thiếu {M(td)}đ</div><em>{M(x["thr"])} / {M(x["tg"])}đ</em><div class=bar><i style="width:{pc:.0f}%"></i></div></div></div></div></div>'''
for rep in reps:
    L1=sorted(G1[rep],key=lambda x:x['tg']-x['thr']);L2=sorted(G2[rep],key=lambda x:x['tg']-x['thr'])
    s1=sum(x['tg']-x['thr'] for x in L1);s2=sum(x['tg']-x['thr'] for x in L2);body=''
    for grp,L,tt,ds,sm in((1,L1,'NHÓM 1 · THIẾU CẢ HÌNH LẪN DOANH SỐ','a',s1),(2,L2,'NHÓM 2 · ĐỦ HÌNH, THIẾU DOANH SỐ TÍCH LŨY','b',s2)):
        body+=f'<div class=sec><div>{tt}<small>Thiếu {sm/1e6:.1f} triệu · ưu tiên suất thiếu ít nhất</small></div><i class={ds}>{len(L)} suất</i></div>'
        if not L:body+='<div class=emp>Không còn suất nào ✓</div>'
        for i,x in enumerate(L,1):
            body+=card(i,x,grp)
            rows.append(['1 · Thiếu cả hình + DS' if grp==1 else '2 · Đủ hình, thiếu DS',rep,x['c'],x['n'],x['addr'],x['visit'],x['prog'],x['lvl'],int(x['cap']),int(x['ok']),tb if (tb:=max(0,6-int(x['ok']))) is not None and grp==1 else 0,x['tg'],x['thr'],x['tg']-x['thr']])
    h=f'''<!doctype html><meta charset=utf8><style>{CSS}</style>
<div class=h><div class=eb>TRƯNG BÀY T12/2026 · NPP TÂM HẠNH · TEAM SS PHÁP</div><h1>{e(rep)}</h1><div class=sub>Danh sách ưu tiên chốt · số liệu đến 28/12/2026 (24/27 ngày công)</div>
<div class=st><div><b>{len(L1)}</b><span>thiếu cả hình + DS</span></div><div><b>{len(L2)}</b><span>đủ hình, thiếu DS</span></div><div><b>{(s1+s2)/1e6:.1f}tr</b><span>DS còn thiếu</span></div></div></div>
{body}<div class=f>• Đạt hình = từ 6 bộ ảnh được duyệt. • Đạt doanh số = thực hiện tích lũy T12 (làm tròn hàng nghìn) ≥ chỉ tiêu chương trình/mức. • Không gồm TBTN Đại sứ Tết Masan.</div>'''
    open(f'tb3_out/{rep}.html','w').write(h)
csv.writer(open('tb3_out/DanhSach_TrungBay_thieu_DS.csv','w',encoding='utf-8-sig',newline='')).writerows(rows)
print(len(reps),sum(len(v) for v in G1.values()),sum(len(v) for v in G2.values()))

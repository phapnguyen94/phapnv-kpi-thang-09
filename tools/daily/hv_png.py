import json,collections,html,sys,os
s=open('/home/claude/phapnv-kpi-thang-09/index.html',encoding='utf8').read()
T=json.JSONDecoder().raw_decode(s[s.index('window.T12_DATA=')+16:])[0]
H=T['hv'];UPD=T['meta']['updated'][:5]
M=lambda v:f"{v:,.0f}".replace(',','.')
BR=[('nn','Omachi'),('cs','Vinacafe'),('kk','Wake up 247'),('ch','Bupnon TEA365')]
def rec(h):
    ds='DAISU' in h['grp'];need1=max(0,.95*h['ct']-h['th'])
    miss=[]
    if ds:
        for k,n in BR:
            if h[k]<150000:miss.append((n,150000-h[k],h[k]))
        t2=f"Còn thiếu {len(miss)}/4 nhãn: "+', '.join(f"{n} thêm {M(m)}đ" for n,m,_ in miss)
        sort2=sum(m for _,m,_ in miss)
    else:
        sort2=max(0,500000-h['b4']);t2=f"Tổng 4 nhãn mới {M(h['b4'])}đ → thêm {M(sort2)}đ (cần ≥ 500.000đ)"
    return dict(h=h,ds=ds,need1=need1,t2=t2,sort2=sort2)
R=[rec(h) for h in H]
def chips(h,ds):
    o=''
    for k,n in BR:
        v=h[k];ok=v>=150000 if ds else v>0
        o+=f'<span class="c {"y" if ok else "n"}">{n}<b>{M(v/1000)}k</b></span>'
    return o
def cap(h):
    c=h.get('capW') or ''
    if not c or c.startswith('An toàn') or c.startswith('Không tracking'):return '–'
    return html.escape(c.replace('VƯỢT cap: ','Vượt cap: ').replace('SẮP CHẠM: ','· Sắp chạm: '))
CSS='''*{box-sizing:border-box}body{margin:0;font-family:Roboto,"DejaVu Sans",Arial,sans-serif;background:#eef2fb;color:#14214f;width:1920px}
.w{padding:36px 44px}.hd{background:linear-gradient(120deg,#0f2a7a,#2447c9 60%,#3b82f6);color:#fff;border-radius:24px;padding:26px 34px;display:flex;justify-content:space-between;align-items:center}
.hd .e{font-size:15px;letter-spacing:.16em;opacity:.8;font-weight:700}.hd .t{font-size:44px;font-weight:800;margin:4px 0}.hd .s{font-size:18px;opacity:.9}
.kp{display:flex;gap:14px}.kp div{background:rgba(255,255,255,.15);border:1px solid rgba(255,255,255,.25);border-radius:18px;padding:12px 24px;text-align:center;font-size:15px;min-width:150px}.kp b{display:block;font-size:40px;line-height:1.1}
.sec{margin:26px 0 10px;display:flex;align-items:center;gap:14px}.sec .tag{padding:8px 20px;border-radius:999px;font-weight:800;font-size:20px;color:#fff}.sec .a{background:#16a34a}.sec .b{background:#f59e0b}.sec .d{font-size:17px;color:#46547f}
table{width:100%;table-layout:fixed;border-collapse:separate;border-spacing:0;background:#fff;border-radius:18px;overflow:hidden;box-shadow:0 6px 22px rgba(20,40,110,.1);font-size:19px}
th{background:#1f3a9e;color:#fff;padding:12px 10px;font-size:16px;text-align:center}td{padding:11px 10px;border-top:1px solid #e8edf8;text-align:center;vertical-align:middle}tr:nth-child(even) td{background:#f7f9ff}
td.l{text-align:left}.nm{font-weight:800;font-size:21px}.sub{font-size:14px;color:#6a7596}
.tp{display:inline-block;padding:3px 12px;border-radius:999px;font-weight:800;font-size:14px;background:#e0e7ff;color:#3730a3}.tp.ds{background:#fef3c7;color:#92400e}
.need{font-weight:800;color:#b91c1c;font-size:21px;white-space:nowrap}.need small{display:block;font-size:13px;color:#6a7596;font-weight:600}
.c{display:inline-block;margin:2px;padding:4px 10px;border-radius:10px;font-size:14px;font-weight:600}.c b{margin-left:6px}.c.y{background:#dcfce7;color:#166534}.c.n{background:#fee2e2;color:#991b1b}
.ms{font-size:16px;text-align:left;color:#7c2d12;font-weight:600}.cap{font-size:13px;color:#6a7596;text-align:left}
.pill{display:inline-block;padding:3px 12px;border-radius:999px;font-weight:800;background:#fef3c7;color:#92400e}
.ft{margin-top:18px;font-size:14px;color:#6a7596;line-height:1.6}.empty{background:#fff;border-radius:18px;padding:24px;font-size:20px;color:#6a7596}'''
def page(rep):
    L=[r for r in R if r['h']['rep']==rep]
    A=sorted([r for r in L if r['h']['nv1']>0 and r['h']['nv2f']<=0],key=lambda r:r['sort2'])
    B=sorted([r for r in L if r['h']['nv1']<=0 and r['h']['nv2f']>0],key=lambda r:r['need1'])
    both=sum(1 for r in L if r['h']['nv1']>0 and r['h']['nv2f']>0);none=sum(1 for r in L if r['h']['nv1']<=0 and r['h']['nv2f']<=0)
    def tr(i,r,kind):
        h=r['h'];nm=f'<td class="l"><div class="nm">{html.escape(h["n"])}</div><div class="sub">{h["c"]}</div></td>'
        tp=f'<td><span class="tp {"ds" if r["ds"] else ""}">{"Đại sứ" if r["ds"] else "VIP"}</span></td>'
        vs=f'<td>{html.escape(h["visit"].replace("Thứ ","T"))}</td>'
        base=f'<td>{M(h["ct"]/1e6*1e6/1e6*1e6/1e6) if False else M(h["ct"]/1000)}k</td><td>{M(h["th"]/1000)}k</td><td><span class="pill">{h["pct"]*100:.0f}%</span></td>'
        if kind=='A':
            return f'<tr><td>{i}</td>{nm}{tp}{vs}{base}<td>{"M%d"%h["lvl"]}</td><td class="need">{M(r["sort2"])}đ<small>thiếu để đạt NV2</small></td><td>{chips(h,r["ds"])}</td><td class="ms">{html.escape(r["t2"])}</td><td class="cap">{cap(h)}</td></tr>'
        return f'<tr><td>{i}</td>{nm}{tp}{vs}{base}<td>–</td><td class="need">{M(r["need1"])}đ<small>thiếu để đạt Mức 1 (95%)</small></td><td>{chips(h,r["ds"])}</td><td class="ms">NV2 đã đạt ✓ · Chốt thêm {M(r["need1"])}đ doanh số total Masan (còn {M(max(0,1.0*h["ct"]-h["th"]))}đ để 100%)</td><td class="cap">{cap(h)}</td></tr>'
    head='<colgroup><col style=\"width:36px\"><col style=\"width:210px\"><col style=\"width:70px\"><col style=\"width:90px\"><col style=\"width:90px\"><col style=\"width:90px\"><col style=\"width:70px\"><col style=\"width:52px\"><col style=\"width:150px\"><col style=\"width:280px\"><col style=\"width:360px\"><col style=\"width:332px\"></colgroup><tr><th>#</th><th>Khách hàng</th><th>Loại</th><th>Ngày viếng</th><th>CT nền</th><th>Đã mua</th><th>% CT</th><th>Mức</th><th>Cần chốt</th><th>4 nhãn trọng điểm (Omachi · Vinacafe · Wake up 247 · Bupnon TEA365)</th><th>Thiếu gì / hướng chốt</th><th>Cảnh báo cap trần</th></tr>'
    def sec(tag,cls,title,desc,rows,kind):
        body=''.join(tr(i+1,r,kind) for i,r in enumerate(rows))
        return f'<div class="sec"><span class="tag {cls}">{tag}</span><b style="font-size:24px">{title} · {len(rows)} KH</b><span class="d">{desc}</span></div>'+(f'<table>{head.split('<tr>')[0]}<thead><tr>{head.split('<tr>',1)[1]}</thead><tbody>{body}</tbody></table>' if rows else '<div class="empty">Không có KH thuộc nhóm này.</div>')
    return f'''<html><head><meta charset="utf8"><style>{CSS}</style></head><body><div class="w"><div class="hd"><div><div class="e">HỘI VIÊN T12 · ƯU TIÊN CHỐT NHIỆM VỤ</div><div class="t">{html.escape(rep)}</div><div class="s">NPP Tâm Hạnh · Team SS Pháp · Số liệu đến {UPD}/2026 · {len(L)} KH hội viên</div></div><div class="kp"><div><b>{len(A)}</b>Đạt NV1<br>chưa NV2</div><div><b>{len(B)}</b>Đạt NV2<br>chưa NV1</div><div><b>{both}</b>Đạt cả 2</div><div><b>{none}</b>Chưa đạt NV nào</div></div></div>
{sec("NHÓM 1","a","Đạt NV1 – chưa đạt NV2","Đã đủ doanh số total (≥95% CT nền) → chốt thêm nhãn trọng điểm để lấy thưởng. Sắp theo mức thiếu ít nhất",A,"A")}
{sec("NHÓM 2","b","Đạt NV2 – chưa đạt NV1","Đã đủ nhãn trọng điểm → chốt thêm doanh số total để đạt Mức 1 (95% CT nền). Sắp theo mức thiếu ít nhất",B,"B")}
<div class="ft"><b>Quy tắc:</b> NV1 = doanh số total Masan đạt Mức 1 (≥95% chỉ tiêu nền; M2 100%, M3 105%). NV2 = nhãn trọng điểm: Đại sứ (BRAND_VIPDAISU) mua đủ 4 nhãn Omachi, Vinacafe, Wake up 247, Bupnon TEA365, mỗi nhãn ≥150.000đ; VIP còn lại tổng 4 nhãn ≥500.000đ (cân đối qua lại giữa các nhãn). Chỉ đạt đủ cả 2 NV mới được thưởng. Doanh số trước chiết khấu, theo file Tracking KPI T12. Cảnh báo cap: SKU vượt cap 110% thì phần vượt không tính thưởng.</div></div></body></html>'''
if __name__=='__main__':
    reps=sorted({h['rep'] for h in H});os.makedirs('/tmp/w/hv_out',exist_ok=True)
    for rep in reps:open(f'/tmp/w/hv_out/{rep}.html','w',encoding='utf8').write(page(rep))
    print(reps)
    import openpyxl
    from openpyxl.styles import Font,PatternFill,Alignment
    wb=openpyxl.Workbook();ws=wb.active;ws.title='Danh sách ưu tiên'
    ws.append(['ĐDKD','Nhóm','Mã KH','Tên KH','Loại','Ngày viếng','CT nền','Đã mua','% CT','Mức','Cần chốt (đ)','Thiếu gì','Cảnh báo cap'])
    for r in sorted(R,key=lambda r:(r['h']['rep'],r['h']['nv1']<=0)):
        h=r['h']
        if h['nv1']>0 and h['nv2f']<=0:g='Đạt NV1 – chưa NV2';need=r['sort2'];note=r['t2']
        elif h['nv1']<=0 and h['nv2f']>0:g='Đạt NV2 – chưa NV1';need=r['need1'];note=f"Thiếu {M(need)}đ doanh số để đạt Mức 1 (95% CT)"
        else:continue
        ws.append([h['rep'],g,h['c'],h['n'],'Đại sứ' if r['ds'] else 'VIP',h['visit'],round(h['ct']),round(h['th']),round(h['pct'],3),int(h['lvl']),round(need),note,(h.get('capW') or '')])
    for c in ws[1]:c.font=Font(bold=True,color='FFFFFF');c.fill=PatternFill('solid',fgColor='1F3A9E')
    for col,w in zip('ABCDEFGHIJKLM',[22,20,10,22,9,16,13,13,8,6,14,60,50]):ws.column_dimensions[col].width=w
    ws.freeze_panes='A2';ws.auto_filter.ref=ws.dimensions
    wb.save('/tmp/w/hv_out/DanhSach_HoiVien_NV1_NV2.xlsx')

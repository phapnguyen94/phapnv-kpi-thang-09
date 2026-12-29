import json,math,html,csv,collections
s=open('/home/claude/phapnv-kpi-thang-09/index.html',encoding='utf8').read();dec=json.JSONDecoder()
G=dec.raw_decode(s[s.index('window.GAME_DATA=')+17:])[0]
FL=lambda x:math.floor(x['t250']+1e-9)+math.floor(x['t500']+1e-9)
by=collections.defaultdict(list)
for x in G:
    if x['ss']=='PHÁP' and not x['g'] and FL(x)>=1:by[x['dd']].append(x)
e=html.escape
tot_kh=sum(len(v) for v in by.values());tot_t=sum(FL(x) for v in by.values() for x in v)
rows=[['ĐDKD','Mã KH','Tên KH','Địa chỉ','Thùng 250g','Thùng 500g','Tổng thùng chưa quay','DS (tr)']]
for dd,L in sorted(by.items(),key=lambda a:-sum(FL(x) for x in a[1])):
    L.sort(key=lambda x:-FL(x))
    th=sum(FL(x) for x in L)
    body=''
    for i,x in enumerate(L,1):
        a,b=math.floor(x['t250']+1e-9),math.floor(x['t500']+1e-9)
        chips=(f'<span class="c a">250g × {a}</span>' if a else '')+(f'<span class="c b">500g × {b}</span>' if b else '')
        body+=f'<div class="r"><div class="n">{i}</div><div class="m"><div class="nm">{e(x["name"])} <small>#{e(str(x["ch"]))}</small></div><div class="ad">{e(x["addr"])}</div><div>{chips}</div></div><div class="t"><b>{FL(x)}</b><span>thùng</span></div></div>'
        rows.append([dd,x['ch'],x['name'],x['addr'],a,b,FL(x),round(x['ds'],2)])
    h=f'''<!doctype html><meta charset=utf8><style>
body{{margin:0;width:720px;background:#f3f4f8;font-family:Roboto,Arial,sans-serif;color:#111}}
.h{{background:linear-gradient(135deg,#b91c1c,#ea580c);color:#fff;padding:26px 24px 22px}}
.h .s{{font-size:13px;opacity:.85;letter-spacing:.5px}}.h h1{{margin:6px 0 2px;font-size:30px}}.h .d{{font-size:15px;opacity:.9}}
.k{{display:flex;gap:12px;margin-top:16px}}.k div{{flex:1;background:rgba(255,255,255,.18);border-radius:12px;padding:10px 14px}}.k b{{display:block;font-size:32px}}.k span{{font-size:13px}}
.r{{display:flex;align-items:center;gap:12px;background:#fff;margin:10px 14px;padding:12px 14px;border-radius:14px;box-shadow:0 1px 3px #0002}}
.n{{width:30px;height:30px;border-radius:50%;background:#fee2e2;color:#b91c1c;font-weight:700;display:flex;align-items:center;justify-content:center;font-size:14px;flex:none}}
.m{{flex:1;min-width:0}}.nm{{font-weight:700;font-size:18px}}.nm small{{color:#888;font-weight:400;font-size:12px}}.ad{{font-size:13px;color:#555;margin:2px 0 5px}}
.c{{display:inline-block;font-size:13px;font-weight:700;border-radius:8px;padding:2px 9px;margin-right:6px}}.a{{background:#fef3c7;color:#92400e}}.b{{background:#dbeafe;color:#1e40af}}
.t{{text-align:center;background:#ea580c;color:#fff;border-radius:12px;padding:6px 12px;flex:none}}.t b{{display:block;font-size:30px;line-height:1}}.t span{{font-size:11px}}
.f{{padding:10px 20px 24px;font-size:12px;color:#666}}</style>
<div class=h><div class=s>GAME ỚT CHINSU · TOCS · NPP TÂM HẠNH · TEAM SS PHÁP</div><h1>{e(dd)}</h1><div class=d>KH đủ điều kiện nhưng CHƯA QUÉT QR / QUAY GAME · số liệu đến 21/12/2026</div>
<div class=k><div><b>{len(L)}</b><span>KH chưa quay</span></div><div><b>{th}</b><span>thùng chưa quay</span></div></div></div>
{body}<div class=f>Chỉ tính KH mua ≥ 1 thùng chẵn (250g / 500g), thùng tính tròn. Mỗi thùng có 1 mã QR. Ưu tiên KH nhiều thùng nhất, nhắc quét QR để nhận chai thưởng.</div>'''
    open(f'gm_out/{dd}.html','w').write(h)
csv.writer(open('gm_out/DanhSach_KH_chua_quay_game_ot.csv','w',encoding='utf-8-sig',newline='')).writerows(rows)
print(len(by),tot_kh,tot_t)

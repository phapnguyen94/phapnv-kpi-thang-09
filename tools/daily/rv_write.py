import sys,json,re,copy;sys.path.insert(0,'/tmp/w')
from rv_make import *
print('block ON7 17/12 sum',sum(f(blk[r['code']][237]) for r in reps))
prev=R['29/12'];D='30'
out,summ,tot,tg,M=make(D,blk,K7,prev)
new=copy.deepcopy(prev)
new['det']=out;new['summ']=summ;new['tg']=tg
new['date']='BÁO CÁO NGÀY  30/12/2026  ·  Thứ 4'
new['src']=prev['src'].replace('29/12/2026 (Thứ 3)','30/12/2026 (Thứ 4, dở ngày đến 07:33)').replace('Đơn mới nhất: 29/12/2026','Đơn mới nhất: 30/12/2026')
new['info']={'Chuỗi ngày DT Onetech':'30/12/2026 (dở ngày)','Ngày đã qua':'25','Tổng ngày kỳ':'27'}
new['days']=prev['days']+['30/12']
fm=lambda x,d=1:('{:,.%df}'%d).format(x)
t=tot
new['cards']=[{'t':'DOANH SỐ (TRIỆU)','p':t[5],'s':f"TH {fm(t[3])} / CT {fm(t[4])}   ·   TH ngày {fm(t[1],1)}"},
 {'t':'ASO OFF + ON · QUẦY MUA HÀNG MỚI','p':t[12],'s':f"TH {fm(t[10],0)} / CT {fm(t[11],0)}   ·   TH ngày {fm(t[8],0)}"},
 {'t':'PC OFF · QUẦY CÓ ĐƠN','p':t[19],'s':f"TH {fm(t[17],0)} / CT {fm(t[18],0)}   ·   TH ngày {fm(t[15],0)}"},
 {'t':'PC ON · QUẦY CÓ ĐƠN','p':t[33],'s':f"TH {fm(t[31],0)} / CT {fm(t[32],0)}   ·   TH ngày {fm(t[29],0)}"}]
tv=tot[56:]
n0=prev['notes'][0]
new['notes']=[f"Hôm nay: ASO NEW OFF {int(tv[7])} quầy + ON {int(tv[8])} quầy  |  LPPC Meat ngày {tv[5]:.2f}, cộng dồn {tv[6]:.2f}  |  ON 7 loại hình có Tea365: ngày {int(round(tot[50]))}, cộng dồn {int(round(tot[52]))}"]+prev['notes'][1:]
# check prev cards formatting
print(prev['cards'][0]['s'],'|',new['cards'][0]['s'],'|',new['notes'][0])
P='/home/claude/phapnv-kpi-thang-09/index.html'
s=open(P,encoding='utf8').read()
i=s.index('window.T12_RVR=')+15;RR,e=dec.raw_decode(s[i:]);RR['30/12']=new
s=s[:i]+json.dumps(RR,ensure_ascii=False,separators=(',',':'))+s[i+e:]
# nhãn cũ trong phần mô tả
m=re.search(r'var B="(\d+)"',s);nb=str(int(m.group(1))+1);s=s.replace(m.group(0),'var B="%s"'%nb)
open(P,'w',encoding='utf8').write(s);open('/home/claude/phapnv-kpi-thang-09/version.json','w').write(json.dumps({"build":nb}));print(nb)

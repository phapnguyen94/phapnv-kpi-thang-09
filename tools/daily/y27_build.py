import pickle,json,sys,re
src=sys.argv[1] if len(sys.argv)>1 else 'T127.pkl'
P=pickle.load(open(src,'rb'))
k=P['KPI THÁNG'];dc=P['Data_Chỉ tiêu']
team={}
for r in dc[2:]:
    if r[3] and r[7] and r[7]!='SS (hiện tại)':team[r[3].strip()]='SS DỰ' if 'Dự' in r[7] else 'SS PHÁP'
# groups from row 3
T=k[3];S=k[4];n=len(T)
starts=[j for j in range(n) if T[j]!='' and j>=3]
grp=[]
for a,b in zip(starts,starts[1:]+[n]):
    grp.append({'t':re.sub(r'\s+',' ',str(T[a])).strip(),'a':a,'b':b})
def cat_of(t,a):
    if a<9:return 'mcp'
    if t.startswith('DOANH SỐ'):return 'ds'
    if t.startswith('ACTIVE ASO'):return 'nentang'
    if t.startswith('GẮN KẾT'):return 'growth'
    if t.startswith('COMBO'):return 'combo'
    if t.startswith('CHƯƠNG TRÌNH HỘI VIÊN'):return 'hv'
    if t.startswith('LE THEO NGÀNH'):return 'le'
    if t.startswith('TRACKING MCP OFF MUA'):return 'chuamua'
    return None
cur=None
for g in grp:
    c=cat_of(g['t'],g['a'])
    if c:cur=c
    elif g['t'][:2].isdigit() and '/' in g['t']:cur='ngay'
    elif re.match(r'(Đại Sứ|TBT|Kệ sắt|TỔNG)',g['t']):cur='display'
    elif g['a']<47:cur='nganh'
    g['c']=cur
def cl(x):
    if isinstance(x,float):
        return int(round(x)) if abs(x)>=1000 else round(x,4)
    return x
rows=[];tot={}
for r in k[5:40]:
    nm=str(r[2]).strip() or str(r[1]).strip()
    if r[0] and r[2]:
        rows.append({'pos':r[0],'code':r[1],'name':nm,'team':team.get(nm,'SS DỰ'),'v':[cl(x) for x in r]})
    elif str(r[1]).strip() in('SS PHÁP','SS DỰ','TÂM HẠNH'):
        tot[str(r[1]).strip()]={'name':str(r[1]).strip(),'v':[cl(x) for x in r]}
print(len(rows),{t:sum(1 for x in rows if x['team']==t) for t in('SS PHÁP','SS DỰ','?')})
for t in('SS PHÁP','SS DỰ'):
    s=sum(x['v'][11] for x in rows if x['team']==t);print(t,s,tot[t]['v'][11])
title=str(k[2][1]);m=re.search(r'THÁNG (\d\d)/(\d{4}).*?Cập nhật: (\d\d/\d\d/\d{4})',title)
wd=k[0][12];el=k[1][14]
Y={'meta':{'month':f'{m.group(2)}-{m.group(1)}','label':f'Tháng {m.group(1)}/{m.group(2)}','updated':m.group(3),'workingDays':wd,'elapsed':el,'pay':{'E':7100000,'HE':9100000,'O':9700000},'source':sys.argv[2] if len(sys.argv)>2 else 'T1_27_Tracking_KPI.xlsx'},
 'groups':grp,'sub':[re.sub(r'\s+',' ',str(x)).strip() for x in S],'rows':rows,'tot':tot}
json.dump(Y,open('y27.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(json.dumps(Y,ensure_ascii=False)),[ (g['t'][:30],g['a'],g['b']) for g in grp][:8],len(grp))

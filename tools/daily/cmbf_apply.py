import json,pickle,re
S=pickle.load(open('/tmp/w/S79.pkl','rb'));K=S['k9']['KPI THÁNG']
def f(x):
    try:return float(x)
    except:return 0.0
kr={str(r[2]).strip():r for r in K[5:] if r[1]}
p='/home/claude/phapnv-kpi-thang-09/index.html';s=open(p,encoding='utf8').read();dec=json.JSONDecoder()
k='window.T12_DATA=';i=s.index(k)+len(k);T,e=dec.raw_decode(s[i:])
old=json.dumps(T['cmbf'],ensure_ascii=False)[:0]
chk=0
for n,v in T['cmbf'].items():
    r=kr.get(n)
    if not r:continue
    for g,b in(('off',123),('on',128),('nh',133)):v[g]=[f(r[b+j]) for j in range(5)]
print('Dũng',T['cmbf']['Võ Văn Dũng'],'tổng Off KH áp dụng/suất Pháp',sum(T['cmbf'][x['name']]['off'][0] for x in T['reps'] if 'Pháp' in x['team']),sum(T['cmbf'][x['name']]['off'][3] for x in T['reps'] if 'Pháp' in x['team']))
s=s[:i]+json.dumps(T,ensure_ascii=False,separators=(',',':'))+s[i+e:]
m=re.search(r'var B="(\d+)"',s);nb=str(int(m.group(1))+1);s=s.replace(m.group(0),'var B="%s"'%nb)
open(p,'w',encoding='utf8').write(s);open('/home/claude/phapnv-kpi-thang-09/version.json','w').write(json.dumps({"build":nb}));print(nb)

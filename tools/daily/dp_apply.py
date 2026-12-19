import json,re,pickle,sys
sys.path.insert(0,'/tmp/w')
from dp_build import build_dp
S=pickle.load(open('/tmp/w/S79.pkl','rb'))
p='/home/claude/phapnv-kpi-thang-09/index.html'
s=open(p,encoding='utf8').read();dec=json.JSONDecoder()
k='window.T12_DATA=';i=s.index(k)+len(k);T,e=dec.raw_decode(s[i:])
pr={r['name'] for r in T['reps'] if 'Pháp' in r['team']}
new=build_dp(S['k9']['T.Bày'],pr)
print(len(T['dp']),'->',len(new),{x:round(sum(d[x] for d in new)/(1e6 if x in('tgd','thd') else 1),1) for x in('tgd','thd','shots','ok','cap','six','el')})
T['dp']=new
s=s[:i]+json.dumps(T,ensure_ascii=False,separators=(',',':'))+s[i+e:]
m=re.search(r'var B="(\d+)"',s);nb=str(int(m.group(1))+1);s=s.replace(m.group(0),'var B="%s"'%nb)
open(p,'w',encoding='utf8').write(s);open('/home/claude/phapnv-kpi-thang-09/version.json','w').write(json.dumps({"build":nb}));print(nb)

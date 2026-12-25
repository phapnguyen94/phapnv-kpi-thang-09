import json,re,collections,sys,pickle
sys.path.insert(0,'/tmp/w')
from cev_build import build_cev,dt
p='/home/claude/phapnv-kpi-thang-09/index.html'
s=open(p,encoding='utf8').read();dec=json.JSONDecoder()
k='window.T12_DATA=';i=s.index(k)+len(k);T,e=dec.raw_decode(s[i:])
cust={c['c'] for c in T['cust']}
new=build_cev(dt,cust,'2026-12-25')
have={(x['c'],x['d'],x['g']) for x in new}
keep=[o for o in T['cev'] if (o['c'],o['d'],o['g']) not in have]
print('giữ lại sự kiện cũ không dựng lại được:',keep)
cev=new+keep;cev.sort(key=lambda x:(x['d'],x['c']))
agg=collections.defaultdict(dict)
for x in cev:
    a=agg[x['c']].setdefault(x['g'],[0.0,0.0]);a[0]+=x['q'];a[1]+=x['v']
for c in T['cust']:c['got']=agg.get(c['c'],{})
print(len(T['cev']),'->',len(cev),max(x['d'] for x in cev),sum(1 for c in T['cust'] if c['got']))
T['cev']=cev
s=s[:i]+json.dumps(T,ensure_ascii=False,separators=(',',':'))+s[i+e:]
m=re.search(r'var B="(\d+)"',s);nb=str(int(m.group(1))+1);s=s.replace(m.group(0),'var B="%s"'%nb)
open(p,'w',encoding='utf8').write(s);open('/home/claude/phapnv-kpi-thang-09/version.json','w').write(json.dumps({"build":nb}));print(nb)
# compare with file per team
S=pickle.load(open('/tmp/w/S79.pkl','rb'))
R=[r for r in T['reps'] if 'Pháp' in r['team']];names={r['name'] for r in R}
for g in('off','on','nh'):
    ev=[x for x in cev if x['g']==g and x['rep'] in names]
    print(g,'tab: KH',len({x['c'] for x in ev}),'suất',sum(x['q'] for x in ev),'DS',round(sum(x['v'] for x in ev)),'| file:',[round(sum(r['cmb'][g][j] for r in R)) for j in range(4)])

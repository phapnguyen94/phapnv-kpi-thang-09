import sys,json,re,collections
sys.path.insert(0,'/tmp/w')
from rv_def import *
UP=sys.argv[1]
p='/home/claude/phapnv-kpi-thang-09/index.html';s=open(p,encoding='utf8').read();dec=json.JSONDecoder()
k='window.T12_DATA=';i=s.index(k)+len(k);T,e=dec.raw_decode(s[i:])
ward={c['c']:c.get('ward') or '—' for c in T['cust']}
X=collections.defaultdict(set);V=collections.defaultdict(set);C=collections.defaultdict(lambda:collections.defaultdict(float))
for r in dt:
    if str(r[13])[3:5]!='12' or r[37]!='N' or int(str(r[13])[:2])>int(UP):continue
    kh=str(r[16]);kk=(ward.get(kh),r[3])
    if kk[0] is None:continue
    C[kk][r[21]]+=f(r[35])
    okq=f(r[28])>=4 or f(r[27])>=1
    if r[21]=='Coffee' and okq:X[kk].add(kh)
    if r[23] in('08TR00038','08TR00055') and okq:V[kk].add(kh)
for o in T['ovW']:
    kk=(o['w'],o['rep']);o['xanh']=len(X[kk]);o['vang']=len(V[kk]);o['cats']=dict(C[kk])
print('xanh',sum(o['xanh'] for o in T['ovW']),'vang',sum(o['vang'] for o in T['ovW']),'cats',sum(sum(o['cats'].values()) for o in T['ovW'])/1e6)
s=s[:i]+json.dumps(T,ensure_ascii=False,separators=(',',':'))+s[i+e:]
m=re.search(r'var B="(\d+)"',s);nb=str(int(m.group(1))+1);s=s.replace(m.group(0),'var B="%s"'%nb)
open(p,'w',encoding='utf8').write(s);open('/home/claude/phapnv-kpi-thang-09/version.json','w').write(json.dumps({"build":nb}));print(nb)

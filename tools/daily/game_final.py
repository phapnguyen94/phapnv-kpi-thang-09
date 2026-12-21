import json,re,math,sys
sys.path.insert(0,'/tmp/w')
from game_recalc import purchases,G as OLD
from game_build import agg
p='/home/claude/phapnv-kpi-thang-09/index.html'
s=open(p,encoding='utf8').read();dec=json.JSONDecoder()
k='window.GAME_DATA=';i=s.index(k)+len(k);_,e=dec.raw_decode(s[i:])
G=[dict(g) for g in OLD]
pbk,paid,ck,co=agg('BaoCaoCTtheoDon_9.xlsx',range(18,27))
t,info=purchases()
import collections
CH=collections.defaultdict(float)
from game_recalc import dt12,n11,f as ff
for rs in(dt12,n11):
    for x in rs:
        if x[23] in('03OT00545','03OT00547','03OT00558') and x[37]=='N':CH[str(x[16])]+=ff(x[27])
FL=lambda a,b:math.floor(a+1e-6)+math.floor(b+1e-6)
out=[];drop=[]
for g in G:
    kk=g['ch'];u=pbk.get(kk,set())|ck.get(kk,set());ch=len(u)
    tra=max(len(paid.get(kk,())),g['tra']);tra=min(tra,ch) if ch else tra
    g['chai'],g['tra'],g['cho']=ch,tra,ch-tra
    g['don']=max(len(co.get(kk,())),len(pbk.get(kk,())));g['g']=1 if ch else 0
    v=t.get(kk,[0,0,0]);g['t250']=round(v[0],3);g['t500']=round(v[1],3);g['ds']=round(v[2],3)
    (out if CH.get(kk,0)>=1 else drop).append(g)
print(len(out),'drop',len(drop),'dropped with prizes:',[(d['ch'],d['name'],d['dd'],d['chai'],d['tra']) for d in drop if d['g']])
print({x:round(sum(g[x] for g in out),1) for x in('t250','t500','ds','chai','tra','cho','g')},'chưa quay',sum(1 for g in out if not g['g']),'old-eligible diff',len(out)-1003)
s=s[:i]+json.dumps(out,ensure_ascii=False)+s[i+e:]
m=re.search(r'var B="(\d+)"',s);nb=str(int(m.group(1))+1);s=s.replace(m.group(0),'var B="%s"'%nb)
open(p,'w',encoding='utf8').write(s);open('/home/claude/phapnv-kpi-thang-09/version.json','w').write(json.dumps({"build":nb}));print(nb)

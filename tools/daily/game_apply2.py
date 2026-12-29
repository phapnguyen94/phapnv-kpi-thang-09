import json,re,math,sys
sys.path.insert(0,'/tmp/w')
from game_recalc import purchases
p='/home/claude/phapnv-kpi-thang-09/index.html'
s=open(p,encoding='utf8').read();dec=json.JSONDecoder()
k='window.GAME_DATA=';i=s.index(k)+len(k);G,e=dec.raw_decode(s[i:])
t,info=purchases()
FL=lambda a,b:math.floor(a+1e-9)+math.floor(b+1e-9)
out=[];drop=[]
for g in G:
    v=t.get(g['ch'])
    if v:g['t250']=round(v[0],3);g['t500']=round(v[1],3);g['ds']=round(v[2],3)
    else:g['t250']=0;g['t500']=0;g['ds']=0
    if FL(g['t250'],g['t500'])>=1:out.append(g)
    else:drop.append(g)
print(len(G),'->',len(out),'drop',len(drop),'dropped with g:',[(d['ch'],d['chai'],d['tra'],d['cho']) for d in drop if d['g']])
print({x:round(sum(g[x] for g in out),1) for x in('t250','t500','ds','chai','tra','cho','g')},'chưa quay',sum(1 for g in out if not g['g']))
s=s[:i]+json.dumps(out,ensure_ascii=False)+s[i+e:]
m=re.search(r'var B="(\d+)"',s);nb=str(int(m.group(1))+1);s=s.replace(m.group(0),'var B="%s"'%nb)
open(p,'w',encoding='utf8').write(s);open('/home/claude/phapnv-kpi-thang-09/version.json','w').write(json.dumps({"build":nb}));print(nb)

import sys,re;sys.path.insert(0,'/tmp/w')
from lt_build import *
def dsx3(upto):
    t=collections.defaultdict(float)
    for r in dt:
        d=str(r[13])
        if d[3:5]=='12' and '08'<=d[:2]<=upto and r[37]=='N' and r[21] not in('Processed Meats','Beer','Home Care'):t[str(r[16])]+=f(r[32])
    return t
# validate 17 Pháp again with ds total
res=compute('19');t=dsx3('19')
print('validate Pháp:',sum(1 for x in rows if x['ss']=='Nguyễn Văn Pháp' and res[x['id']]['st']==x['st'] and abs(t[x['id']]-x['ds'])<1),'/102')
res=compute('23');t=dsx3('23')
for x in rows:
    c=res[x['id']];x['st']=c['st'];x['ds']=t[x['id']];x['tra']=c['tra']
    for k in('dtra','otra','str'):
        if k in c:x[k]=c[k]
        else:x.pop(k,None)
L['last']='2026-12-23'
print(collections.Counter(x['st'] for x in rows),collections.Counter((x['ss'][-4:],x['st']) for x in rows))
p='/home/claude/phapnv-kpi-thang-09/index.html'
s2=open(p,encoding='utf8').read()
i=s2.index('window.LT_DATA=')+15;_,e=dec.raw_decode(s2[i:])
s2=s2[:i]+json.dumps(L,ensure_ascii=False,separators=(',',':'))+s2[i+e:]
m=re.search(r'var B="(\d+)"',s2);nb=str(int(m.group(1))+1);s2=s2.replace(m.group(0),'var B="%s"'%nb)
open(p,'w',encoding='utf8').write(s2);open('/home/claude/phapnv-kpi-thang-09/version.json','w').write(json.dumps({"build":nb}));print(nb)

import sys,json,re,copy,collections;sys.path.insert(0,'/tmp/w')
import aso_build as ab
from aso_build import *
def bname2(r):
    g=str(r[22])
    if 'Komi' in g and 'Kokomi' not in g:return 'Komi'
    if 'Vĩnh Hảo' in g:return 'Vĩnh Hảo'
    return bname(r)
TEAM='Team SS Pháp'
def recompute(A,upto):
    A=copy.deepcopy(A);cg={c['c']:c['g'] for c in A['cust']}
    brm=collections.defaultdict(lambda:[0.0,set()]);ngm=collections.defaultdict(lambda:[0.0,set()]);tm=collections.defaultdict(lambda:[0.0,set()]);cbm=collections.defaultdict(lambda:[0.0,set()]);khm=collections.defaultdict(float);cu=collections.defaultdict(float)
    def add(m,key,v,k):
        x=m[key];x[0]+=v
        if v>0:x[1].add(k)
    reps=[r for r in A['br'] if r!=TEAM]
    for r in dt:
        d=str(r[13])
        if d[3:5]!='12' or d[:2]>upto or r[37]!='N':continue
        v=f(r[32]);rep=r[3];k=str(r[16]);b=bname2(r);ng=r[21]
        if rep not in reps:continue
        for who in(rep,TEAM):
            add(brm,(who,ng,b),v,(rep,k));add(ngm,(who,ng),v,(rep,k));add(tm,who,v,(rep,k))
            g=cg.get(k)
            if g:
                for gg in(g,'ALL'):add(cbm,(gg,who,ng,b),v,(rep,k))
        khm[(rep,ng,b,k)]+=v;cu[k]+=v
    for who,L in A['br'].items():
        for x in L:c=brm.get((who,x['ng'],x['br']),[0.0,set()]);x['ds'][3]=c[0];x['aso'][3]=len(c[1])
    for who,L in A['ng'].items():
        for x in L:c=ngm.get((who,x['ng']),[0.0,set()]);x['ds'][3]=c[0];x['aso'][3]=len(c[1])
    for who,x in A['tot'].items():c=tm.get(who,[0.0,set()]);x['ds'][3]=c[0];x['aso'][3]=len(c[1])
    for c in A['cust']:c['d'][3]=cu.get(c['c'],0.0)
    for g,D in A['cb'].items():
        for who,L in D.items():
            for x in L:c=cbm.get((g,who,x['ng'],x['br']),[0.0,set()]);x['ds'][3]=c[0];x['aso'][3]=len(c[1])
    for key,L in A['kh'].items():
        rep,ng,b=key.split('|')
        for row in L:row[7]=khm.get((rep,ng,b,row[1]),0.0)
    return A
def cmp(A,B):
    n=t=0
    def w(a,b):
        nonlocal n,t
        if isinstance(a,dict):
            for k in a:w(a[k],b[k])
        elif isinstance(a,list):
            for x,y in zip(a,b):w(x,y)
        elif isinstance(a,(int,float)) and not isinstance(a,bool):
            t+=1;n+=abs(a-b)<1
    w(A,B);return n,t
if __name__=='__main__':
    B=recompute(A,'23');print('so với dữ liệu cũ (23/12): khớp',cmp(A,B))
    C=recompute(A,'24');print('24 vs 23',cmp(B,C))
    C['meta']['asOf']='24/12/2026';C['meta']['passed']=21
    p='/home/claude/phapnv-kpi-thang-09/index.html';s2=open(p,encoding='utf8').read()
    k='<script id="aso-drill-data-12" type="application/json">';i=s2.index(k)+len(k);_,e=dec.raw_decode(s2[i:])
    s2=s2[:i]+json.dumps(C,ensure_ascii=False,separators=(',',':'))+s2[i+e:]
    m=re.search(r'var B="(\d+)"',s2);nb=str(int(m.group(1))+1);s2=s2.replace(m.group(0),'var B="%s"'%nb)
    open(p,'w',encoding='utf8').write(s2);open('/home/claude/phapnv-kpi-thang-09/version.json','w').write(json.dumps({"build":nb}));print(nb,C['tot'][TEAM])

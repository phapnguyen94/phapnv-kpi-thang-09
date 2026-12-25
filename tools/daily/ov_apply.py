import sys,json,re,copy,collections;sys.path.insert(0,'/tmp/w')
import ov_build as ob
from ov_build import *
from mtn_build import brand as mb
def leafkey2(r):
    g=str(r[22]);o=sku2o.get(str(r[23]).strip())
    if o is not None and o in o2b:return (r[21],o2b[o],o)
    if ('Komi' in g and 'Kokomi' not in g) or 'Vĩnh Hảo' in g or 'Vivant' in g:return (r[21],'Khác','Khác')
    if 'Phil' in g:return (r[21],'Wake up','Khác')
    b=mb(g,r[21]);return (r[21],b or 'Khác','Khác')
cust={c['c']:c for c in T['cust']}
def recompute(Tin,upto):
    T2=copy.deepcopy(Tin)
    leaf=collections.defaultdict(lambda:[0.0,set(),0,set()]);vipm=collections.defaultdict(lambda:[0.0,set()]);onm=collections.defaultdict(lambda:[set(),set(),set(),0]);offm=collections.defaultdict(lambda:[set(),set()])
    keyw=lambda rep,k:(cust.get(k,{}).get('ward'),rep)
    for r in dt:
        d=str(r[13])
        if d[3:5]!='12' or d[:2]>upto or r[37]!='N':continue
        rep=r[3];k=str(r[16]);c=cust.get(k)
        lk=leafkey2(r)
        for who in((rep,None),)+(((keyw(rep,k)),) if c else ()):
            x=leaf[(who,)+lk];x[0]+=f(r[32]);x[1].add(k);x[2]+=1;x[3].add(r[6])
            if c:
                if 'On' in c['ch']:
                    m=onm[who];m[0].add(k);m[1].add(r[6])
                    if 'Búp Non' in str(r[22]):m[2].add(k)
                else:
                    m=offm[who];m[0].add(k);m[1].add(r[6])
                t='LE' if c['type']=='LẺ' else c['type']
                key=(who,'ON' if 'On' in c['ch'] else t);vm=vipm[key];vm[0]+=f(r[32]);vm[1].add(k)
    def fill(node,who):
        for ng,nv in node['tree'].items():
            tt=[0.0,0,0,0]
            for b,bv in nv['b'].items():
                bt=[0.0,set(),0,set()]
                for o,ov in bv['o'].items():
                    x=leaf.get((who,ng,b,o),[0.0,set(),0,set()]);ov[1]=x[0];ov[2]=len(x[1]);ov[3]=x[2];ov[4]=len(x[3])
        # brand + ngành sums (KH distinct at brand level need sets)
        for ng,nv in node['tree'].items():
            nk=set();nl=0;no=set();nds=0.0
            for b,bv in nv['b'].items():
                bk=set();bl=0;bo=set();bds=0.0
                for o in bv['o']:
                    x=leaf.get((who,ng,b,o))
                    if x:bk|=x[1];bl+=x[2];bo|=x[3];bds+=x[0]
                bv['t'][1]=bds;bv['t'][2]=len(bk);bv['t'][3]=bl;bv['t'][4]=len(bo)
                nk|=bk;nl+=bl;no|=bo;nds+=bds
            nv['t'][1]=nds;nv['t'][2]=len(nk);nv['t'][3]=nl;nv['t'][4]=len(no)
        for t,vv in node['vip'].items():
            m=vipm.get((who,t),[0.0,set()]);vv[2]=m[0];vv[1]=len(m[1])
        m=onm.get(who,[set(),set(),set(),0]);node['onoff']['on'][1]=len(m[0]);node['onoff']['on'][2]=len(m[1]);node['onoff']['on'][3]=len(m[2])
        m=offm.get(who,[set(),set()]);node['onoff']['off'][1]=len(m[0]);node['onoff']['off'][2]=len(m[1])
    for rep,node in T2['ov'].items():fill(node,(rep,None))
    for node in T2['ovW']:fill(node,(node['w'],node['rep']))
    return T2
def cmp(A,B,path=''):
    n=t=0
    if isinstance(A,dict):
        for k in A:
            a,b=cmp(A[k],B[k]);n+=a;t+=b
    elif isinstance(A,list):
        for x,y in zip(A,B):
            a,b=cmp(x,y);n+=a;t+=b
    elif isinstance(A,(int,float)) and not isinstance(A,bool):t=1;n=int(abs(A-B)<1)
    return n,t
if __name__=='__main__':
    O={'ov':T['ov'],'ovW':T['ovW']}
    B=recompute(T,'24');print('ov khớp số cũ 24/12:',cmp(T['ov'],B['ov']),'ovW',cmp(T['ovW'],B['ovW']))
    if len(sys.argv)>1:
        C=recompute(T,'25');print('đổi so với 24:',cmp(B['ov'],C['ov']))
        p='/home/claude/phapnv-kpi-thang-09/index.html';s2=open(p,encoding='utf8').read();k='window.T12_DATA=';i=s2.index(k)+len(k);T0,e=dec.raw_decode(s2[i:])
        T0['ov']=C['ov'];T0['ovW']=C['ovW']
        s2=s2[:i]+json.dumps(T0,ensure_ascii=False,separators=(',',':'))+s2[i+e:]
        m=re.search(r'var B="(\d+)"',s2);nb=str(int(m.group(1))+1);s2=s2.replace(m.group(0),'var B="%s"'%nb)
        open(p,'w',encoding='utf8').write(s2);open('/home/claude/phapnv-kpi-thang-09/version.json','w').write(json.dumps({"build":nb}));print(nb)

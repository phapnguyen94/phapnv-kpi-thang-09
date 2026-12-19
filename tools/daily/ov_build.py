import sys,json,collections,pickle;sys.path.insert(0,'/tmp/w')
from fund2 import dt,f
S=pickle.load(open('/tmp/w/S79.pkl','rb'));m=S['k9']['DMS_Map']
sku2o={str(r[0]).strip():str(r[1]).strip() for r in m[1:] if r[0]!=''}
o2b={}
for r in m[1:]:
    if r[4]!='' and r[5]!='':o2b[str(r[4]).strip()]=str(r[5]).strip()
s=open('/home/claude/phapnv-kpi-thang-09/index.html',encoding='utf8').read();dec=json.JSONDecoder()
T=dec.raw_decode(s[s.index('window.T12_DATA=')+16:])[0]
def leafkey(r):
    o=sku2o.get(str(r[23]).strip())
    if o is None:return (r[21],'Khác','Khác')
    return (r[21],o2b.get(o,'Khác'),o)
def agg(upto):
    A=collections.defaultdict(lambda:[0.0,set(),0,set()])
    for r in dt:
        d=str(r[13])
        if d[3:5]!='12' or d[:2]>upto or r[37]!='N':continue
        k=leafkey(r);x=A[(r[3],)+k];x[0]+=f(r[35]);x[1].add(str(r[16]));x[2]+=1;x[3].add(r[6])
    return A
if __name__=='__main__':
    A=agg('17');ok=collections.Counter();bad=[]
    for rep,v in T['ov'].items():
        for ng,nv in v['tree'].items():
            for b,bv in nv['b'].items():
                for o,ov in bv['o'].items():
                    x=A.get((rep,ng,b,o),[0,set(),0,set()]);ok['n']+=1
                    good=abs(x[0]-ov[1])<1 and len(x[1])==ov[2] and x[2]==ov[3] and len(x[3])==ov[4]
                    ok['ok']+=good
                    if not good and len(bad)<6:bad.append((rep[:8],ng,b,o,ov[1:],[round(x[0]),len(x[1]),x[2],len(x[3])]))
    print(ok,bad)

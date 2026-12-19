import sys,json,collections;sys.path.insert(0,'/tmp/w')
from mtn_build import brand,dt,f
s=open('/home/claude/phapnv-kpi-thang-09/index.html',encoding='utf8').read();dec=json.JSONDecoder()
k='<script id="aso-drill-data-12" type="application/json">';i0=s.index(k)+len(k);A,ae=dec.raw_decode(s[i0:])
REN={'Compact':'Lemona / Compact','Vivant':'Vivant'}
def bname(r):
    b=brand(r[22],r[21]);return REN.get(b,b)
def agg(upto):
    br=collections.defaultdict(lambda:[0.0,set()]);cust=collections.defaultdict(float);khb=collections.defaultdict(float)
    for r in dt:
        d=str(r[13])
        if d[3:5]!='12' or d[:2]>upto or r[37]!='N':continue
        v=f(r[32]);b=bname(r);rep=r[3]
        x=br[(rep,r[21],b)];x[0]+=v
        if v>0:x[1].add(str(r[16]))
        cust[str(r[16])]+=v;khb[(rep,r[21],b,str(r[16]))]+=v
    return br,cust,khb
if __name__=='__main__':
    br,cust,khb=agg('17')
    ok=collections.Counter();bad=[]
    for rep,L in A['br'].items():
        if rep=='Team SS Pháp':continue
        for x in L:
            c=br.get((rep,x['ng'],x['br']),[0.0,set()]);ok['n']+=1
            ok['ds']+=abs(c[0]-x['ds'][3])<1;ok['aso']+=len(c[1])==x['aso'][3]
            if abs(c[0]-x['ds'][3])>=1 and len(bad)<6:bad.append((rep[:8],x['ng'],x['br'],x['ds'][3],round(c[0])))
    ok2=sum(1 for c in A['cust'] if abs(cust.get(c['c'],0)-c['d'][3])<1)
    print(ok,bad,'cust',ok2,len(A['cust']))
    n=0;t=0
    for key,L in A['kh'].items():
        rep,ng,b=key.split('|')
        for row in L:
            t+=1;n+=abs(khb.get((rep,ng,b,row[1]),0)-row[7])<1
    print('kh',n,t)

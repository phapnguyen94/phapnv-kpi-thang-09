import sys,collections,json,pickle
sys.path.insert(0,'/tmp/w')
S=pickle.load(open('/tmp/w/S79.pkl','rb'))
mq=S['k9']['MOQ']
def f(x):
    try:return float(x)
    except:return 0.0
grp={};sku2g={}
for r in mq[4:]:
    if r[0]!='' and r[1]!='':grp[str(r[1]).strip()]=(f(r[2]),f(r[3]),str(r[4]).strip())
    if r[9]!='' and r[12]!='':sku2g[str(r[9]).strip()]=str(r[12]).strip()
def build(upto):
    dt=[r for r in S['k9']['DT Onetech'][4:] if r[3]!='' and r[37]=='N' and str(r[13])[3:5]=='12' and int(str(r[13])[:2])<=upto]
    og=collections.defaultdict(float);osk=collections.defaultdict(float)
    for r in dt:
        g=sku2g.get(str(r[23]).strip())
        if g and g in grp:
            u=grp[g][2];q=f(r[27]) if u=='Thùng' else f(r[28])+f(r[27])*f(r[26])
            og[(r[6],g)]+=q;osk[(r[6],str(r[23]).strip())]+=q
    A=collections.defaultdict(lambda:collections.defaultdict(lambda:[set(),0,0.0]))  # (rep,ward?)->scope->[pcset,lines,ds]
    out=[]
    for r in dt:
        g=sku2g.get(str(r[23]).strip());ok=False
        if g and g in grp:
            ok=og[(r[6],g)]>=grp[g][0]
            if ok and grp[g][1]>0:ok=osk[(r[6],str(r[23]).strip())]>=grp[g][1]
        out.append((r,ok and f(r[32])>0))
    return out
def agg(out,keyf):
    A=collections.defaultdict(lambda:{k:[set(),0,0.0] for k in('all','xm','offall','off','on','meat')})
    for r,ok in out:
        k=keyf(r);ng=r[21];ch='Off' in str(r[39]);a=A[k];kd=(str(r[16]),str(r[13])[:2])
        xm=ng not in('Processed Meats','Beer');d=f(r[35])
        sc=['all']+(['xm'] if xm else [])+(['offall'] if ch else [])+(['off'] if ch and xm else [])+(['on'] if (not ch) and xm else [])+(['meat'] if ng=='Processed Meats' else [])
        for s in sc:
            x=a[s];x[2]+=d
            if ok:x[0].add(kd);x[1]+=1
    return A
if __name__=='__main__':
    out=build(20);A=agg(out,lambda r:r[3])
    K=S['k9']['KPI THÁNG'];kr={str(r[2]).strip():r for r in K[5:] if r[1]}
    bad=0;tot=0
    for n,a in A.items():
        r=kr.get(n)
        if not r:continue
        tot+=1
        ex=(r[68],r[69],r[71],r[72],r[74],r[75]);got=(len(a['xm'][0]),a['xm'][1],len(a['meat'][0]),a['meat'][1],len(a['off'][0]),a['off'][1])
        if any(abs(f(x)-y)>0.5 for x,y in zip(ex,got)):
            bad+=1
            if bad<6:print(n,ex,got)
    print('reps',tot,'khác file',bad)

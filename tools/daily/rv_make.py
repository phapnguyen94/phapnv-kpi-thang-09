import sys,json,collections,copy;sys.path.insert(0,'/tmp/w')
from rv_build import *
K7={str(r[1]).strip():r for r in S['k7']['KPI THÁNG'][5:] if r[1]}
def make(D,KC,KP,prev):
    det,M,tg=build(D,KC,KP)
    rowsv=[d['v'] for d in det]
    tv=[]
    # sums for additive blocks
    for m in range(8):
        base=m*7
        if m==3:continue
        col=[v[base:base+7] for v in rowsv]
        mt=sum(c[0] for c in col);kq=sum(c[1] for c in col);th=sum(c[3] for c in col);ct=sum(c[4] for c in col)
        tv.append((m,[mt,kq,kq-mt,th,ct,th/ct if ct else 0,th-ct*tg]))
    T_={m:x for m,x in tv}
    sl=sum(v[57] for v in rowsv);sp=sum(v[58] for v in rowsv);cl=sum(v[59] for v in rowsv);cpp=sum(v[60] for v in rowsv)
    lp=sl/sp if sp else 0;lc=cl/cpp if cpp else 0
    T_[3]=[4.5,lp,lp-4.5,lc,4.5,lc/4.5,lc-4.5]
    mk=sum(d['_k']['mline'] for d in det);mkh=sum(d['_k']['mkh'] for d in det)
    mc=sum(d['_c']['mline'] for d in det);mckh=sum(d['_c']['mkh'] for d in det)
    tot=[]
    for m in range(8):tot+=T_[m]
    tot+=[None,sl,sp,cl,cpp,mk/mkh if mkh else 0,mc/mckh if mckh else 0,sum(v[63] for v in rowsv),sum(v[64] for v in rowsv),None,None,None]
    out=[{'n':d['n'],'pos':d['pos'],'v':d['v']} for d in det]+[{'n':'TỔNG SS PHÁP','pos':None,'v':tot}]
    summ=[]
    labs=[x[0] for x in prev['summ']]
    for m in range(8):
        t=tot[m*7:m*7+7]
        nd=sum(1 for v in rowsv if v[m*7+1]>=v[m*7]);nc=sum(1 for v in rowsv if v[m*7+5]>=(1.0 if m==3 else tg))
        thr=1.0 if m==3 else tg
        summ.append([labs[m],t[0],t[0],t[1],t[1]/t[0] if t[0] else 0,nd,15-nd,t[3],t[4],t[5],thr,nc,15-nc,'▲ Đạt nhịp' if t[5]>=thr else '▼ Chậm nhịp'])
    return out,summ,tot,tg,M
if __name__=='__main__':
    prev=R['17/12'];out,summ,tot,tg,M=make('17',K7,None,prev)
    bad=0
    for a,b in zip(tot,prev['det'][-1]['v']):
        if a is None and b is None:continue
        if a is None or b is None or abs(a-b)>1e-6:bad+=1;print('tot',a,b)
    for x,y in zip(summ,prev['summ']):
        for i,(a,b) in enumerate(zip(x,y)):
            if isinstance(a,str):
                if a!=b:print('summ str',i,a,b)
            elif abs(a-b)>1e-6:print('summ',x[0][:8],i,round(a,3),round(b,3))

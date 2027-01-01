import sys,json,collections;sys.path.insert(0,'/tmp/w')
from moq import *
R,_=dec.raw_decode(s[s.index('window.T12_RVR=')+15:])
cp={str(r[1]).strip():r[0] for r in K[5:] if r[1]}
reps=[r for r in T['reps'] if 'Pháp' in r['team']]
l7={k['c'] for k in T['mtn']['kh'] if k['ch']=='on' and k['l7']}
chn={c['c']:c['ch'] for c in T['cust']}
def daymet(d):
    rows=dayrows(d)
    line,pc,lm,pm=lines_pc(rows)
    out,_l,_m=metrics(rows,d)
    res={}
    for r in reps:
        n=r['name'];o=out[n]
        mrows=[x for x in rows if x[3]==n and x[21]=='Processed Meats']
        res[n]={'ds':sum(f(x[32]) for x in rows if x[3]==n)/1e6,'new':len(o['new']),
         'newoff':sum(1 for k in o['new'] if 'off premise' in str(chn.get(k,'')).lower()),'newon':sum(1 for k in o['new'] if 'on premise' in str(chn.get(k,'')).lower()),
         'pcoff':len(o['pcoff']),'pcon':len(o['pcon']),'line':line[n],'pc':len(pc[n]),
         'mline':len(mrows),'mkh':len({str(x[16]) for x in mrows}),
         'xanh':len(o['xanh']),'vang':len(o['vang']),'tea':len({k for k in o['tea'] if k in l7})}
    return res
DAYS=['01','02','03','04','05','07','08','09','10','11','12','14','15','16','17','18','19','21','22','23','24','25','26','28','29','30','31']
KPREV=None
def build(D,KC=None,KP=None):
    ds=[x for x in DAYS if x<=D];tg=len(ds)/27
    ds=[x for x in sorted(set(DAYS)|{'13','20','27'}) if x<=D];M={d:daymet(d) for d in ds}
    det=[];tot=None
    for r in reps:
        n=r['name'];b=blk[r['code']];cum=collections.Counter()
        for d in ds:
            for k,v in M[d][n].items():cum[k]+=v
        k=M[D][n]
        if KC:
            fb=KC[r['code']]
            for key,col in(('new',44),('xanh',48),('vang',52),('tea',85)):cum[key]=f(fb[col])
            if KP:k=dict(k);k['new']=f(fb[44])-f(KP[r['code']][44])
        CT={'ds':f(b[9])/1e6,'aso':f(b[43]),'pcoff':f(b[55]),'pcon':f(b[80]),'xanh':f(b[47]),'vang':f(b[51]),'tea':f(b[84])}
        v=[]
        def blkm(key,kq,th):
            ct=CT[key];mt=ct/27
            v.extend([mt,kq,kq-mt,th,ct,th/ct if ct else 0,th-ct*tg])
        blkm('ds',k['ds'],cum['ds']);blkm('aso',k['new'],cum['new']);blkm('pcoff',k['pcoff'],cum['pcoff'])
        lp=k['line']/k['pc'] if k['pc'] else 0;lc=cum['line']/cum['pc'] if cum['pc'] else 0
        v.extend([4.5,lp,lp-4.5,lc,4.5,lc/4.5,lc-4.5])
        blkm('pcon',k['pcon'],cum['pcon']);blkm('xanh',k['xanh'],cum['xanh']);blkm('vang',k['vang'],cum['vang']);blkm('tea',k['tea'],cum['tea'])
        mlp=k['mline']/k['mkh'] if k['mkh'] else 0;mlc=cum['mline']/cum['mkh'] if cum['mkh'] else 0
        v.extend([None,k['line'],k['pc'],cum['line'],cum['pc'],mlp,mlc,k['newoff'],k['newon'],None,None,None])
        det.append({'n':n,'pos':cp[r['code']],'v':v,'_k':k,'_c':dict(cum),'_CT':CT})
    return det,M,tg
if __name__=='__main__':
    det,M,tg=build('17')
    old={d['n']:d for d in R['17/12']['det'] if d['pos']}
    bad=collections.Counter()
    for d in det:
        o=old[d['n']]['v']
        for i,(a,b) in enumerate(zip(d['v'],o)):
            if a is None and b is None:continue
            if a is None or b is None or abs(a-b)>1e-6:bad[i]+=1
    print(sorted(bad.items()))

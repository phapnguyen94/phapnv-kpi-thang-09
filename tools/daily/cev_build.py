import json,collections,sys
sys.path.insert(0,'/tmp/w')
from fund2 import dt,f,O
def build_cev(dt,cust,upto='2026-12-31',reps=None):
    bill=collections.defaultdict(float)
    for r in dt:
        if r[37]=='N':bill[r[6]]+=f(r[35])
    og=collections.defaultdict(lambda:[0.0,None,None,None,None])
    for r in dt:
        if r[37]=='Y' and r[23] in('03OT00547','08TL001') and str(r[16]) in cust and r[3]!='':
            d=str(r[13])[6:10]+'-'+str(r[13])[3:5]+'-'+str(r[13])[:2]
            if d>upto:continue
            g='on' if r[23]=='08TL001' else ('off' if r[39]=='Kênh Off Premise' else 'nh')
            o=og[(r[6],g)];o[0]+=f(r[28])+f(r[27])*f(r[26]);o[1]=str(r[16]);o[2]=d;o[3]=r[3]
    ev=collections.defaultdict(lambda:{'q':0.0,'v':0.0,'rep':None})
    cap={'off':2,'on':3,'nh':3}
    for (od,g),o in og.items():
        e=ev[(o[1],o[2],g)];e['q']+=min(cap[g],o[0]);e['v']+=bill[od];e['rep']=o[3]
    return [{'c':k[0],'rep':e['rep'],'d':k[1],'g':k[2],'q':e['q'],'v':e['v']} for k,e in sorted(ev.items(),key=lambda a:(a[0][1],a[0][0]))]
if __name__=='__main__':
    cust={c['c'] for c in O['cust']}
    new=build_cev(dt,cust,'2026-12-17')
    nk={(e['c'],e['d'],e['g']):e for e in new}
    ok=0;tot=0;bad=[]
    for o in O['cev']:
        k=(o['c'],o['d'],o['g']);n=nk.get(k);tot+=1
        if n and abs(n['q']-o['q'])<1e-6 and abs(n['v']-o['v'])<1 and n['rep']==o['rep']:ok+=1
        elif len(bad)<5:bad.append((k,o['q'],o['v'],n and (n['q'],n['v'])))
    print(ok,tot,len(new),bad,[k for k in nk if k not in {(o['c'],o['d'],o['g']) for o in O['cev']}][:5])

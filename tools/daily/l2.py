import os
YR=os.environ.get('YR','2026');YM=os.environ.get('YM','2026-12')
import json,copy,pickle,collections,sys
sys.path.insert(0,'/tmp/w')
from l1 import cmp
def n(x):
    if x=='' or x is None:return 0.0
    try:return float(x)
    except:return None
def autoMap(old_list,keyold,rows,maxc=6):
    cand={}
    for o in old_list:
        r=rows.get(str(o[keyold]).strip())
        if r is None:continue
        for k,v in o.items():
            if isinstance(v,(dict,list,bool)) or v is None or isinstance(v,str):continue
            cs={j for j,x in enumerate(r) if n(x) is not None and abs(n(x)-v)<=1e-6*max(1,abs(v))}
            cand[k]=cand[k]&cs if k in cand else cs
    mp={}
    for k,cs in cand.items():
        if 0<len(cs)<=maxc:mp[k]=min(cs)
    return mp
def build_l2(S,Dold,upd,elapsed,dt_orders,K7S=None):
    D=copy.deepcopy(Dold)
    K=S['KPI THÁNG'];kr={str(r[1]).strip():r for r in K[5:] if r[1]}
    # mapping learned from K7 sheet (reference)
    KK=K7S['KPI THÁNG'];kr7={str(r[1]).strip():r for r in KK[5:] if r[1]}
    mk=autoMap(Dold['kpis'],'code',kr7);ma=autoMap(Dold['aso'],'code',kr7)
    for lst,mp in (('kpis',mk),('aso',ma)):
        for o in D[lst]:
            r=kr.get(o['code'])
            if not r:continue
            for k,j in mp.items():o[k]=n(r[j])
    # monthly T12
    tot={x['code']:x for x in D['kpis']}
    for m in D['monthly']:
        k=tot.get(m['code'])
        if k:
            mm=m['months'][-1];mm.update(target=k['target'],actual=k['actual'],achievement=k['achievement'])
    # mcp
    M=S['MCP'];mr={str(r[0]):r for r in M[4:] if r[0]!=''}
    M7=K7S['MCP'];mr7={str(r[0]):r for r in M7[4:] if r[0]!=''}
    mm_=autoMap(Dold['mcp'],'customerCode',mr7)
    by=collections.defaultdict(set)
    for r in dt_orders:
        if r[13] and r[16]!='':
            d=str(r[13])[:10]
            if d[3:5]==os.environ.get('MM','12') and d[:2]<=upd[:2]:by[str(r[16])].add(d[:2])
    for o in D['mcp']:
        r=mr.get(o['customerCode'])
        if not r:continue
        for k,j in mm_.items():o[k]=n(r[j])
        o['purchased']=o['totalSales']>0;o['tea365Purchased']=o['tea365Sales']>0
        ds=sorted(by.get(o['customerCode'],set()));o['ordDates']=','.join(ds);o['ordDays']=len(ds);o['ordLast']=(YM+'-'+ds[-1]) if ds else o['ordLast'] if False else ((YM+'-'+ds[-1]) if ds else '')
    # meta
    mt=D['meta'];mt['updated']=upd+'/'+YR;mt['elapsedDays']=float(elapsed) if isinstance(mt['elapsedDays'],float) else elapsed;mt['progress']=round(elapsed/mt['workingDays'],4);mt['salesUpdated']=upd+'/'+YR;mt['ordAsOf']=YM+'-'+upd[:2]
    mt['title']=mt['title'].replace(Dold['meta']['updated'],upd+'/'+YR)
    return D,mk,ma,mm_
if __name__=='__main__':
    S=pickle.load(open('/tmp/w/S79.pkl','rb'));D=json.load(open('/tmp/w/old_D12.json'))
    # validation on K7 using K9 DT restricted to <=17 (equivalent)
    N,mk,ma,mm=build_l2(S['k7'],D,'17/12',15,S['k9']['DT Onetech'][4:],S['k7'])
    for k in('kpis','aso','monthly','mcp'):
        d=cmp(D[k],N[k],k);print(k,d or 'MATCH')
    print(len(mk),len(ma),len(mm))
    print({k:(D['meta'][k],N['meta'][k]) for k in D['meta'] if D['meta'][k]!=N['meta'][k]})

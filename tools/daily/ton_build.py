import glob,collections,json
from python_calamine import CalamineWorkbook as W
up='/mnt/user-data/uploads/'
def rd(p):return W.from_path(glob.glob(up+p)[0]).get_sheet_by_index(0).to_python()
def build(tonfile,dsfile,old):
    t=rd(tonfile);ts=str(t[1][0]);R=[r for r in t[4:] if r[0]!='']
    oldby={r['ma']:r for r in old['rows']}
    rows=[]
    for r in R:
        ma=str(r[7]);o=oldby.get(ma) or oldby.get(ma+'Z')
        g='posm' if r[11]=='POSM' else ('z' if (o and o['g']=='z') or ma.endswith('Z') else 'sku')
        d={'g':g,'ma':ma if not(o and o['ma']!=ma) else o['ma'],'ten':(o['ten'] if o and o['g']=='z' else r[8]),'nganh':r[12],'std':str(r[13]),'nhom':r[15],'ngung':r[16]!='Đang bán','dvc':r[9],'dvl':r[10],
           'quy':r[18],'chan':r[19],'le':r[20],'tong':r[21],'gia':r[17],'tien':r[22],'upd':str(r[27])[:16],'ban':(o['ban'] if o else 0)}
        rows.append(d)
    return ts,rows

def pending(dsfile):
    r=rd(dsfile)[3:];P=collections.OrderedDict()
    st=collections.Counter();so=set();ln=0
    for x in r:
        if x[2]=='Chờ NVT đặt xe':
            p=P.setdefault(str(x[10]),{'q':0.0,'n':str(x[11]),'u':x[15]});p['q']+=x[16] or 0;so.add(x[1]);ln+=1;st[x[2]]+=1
    return P,{'so':len(so),'lines':ln,'st':dict(st)}
def apply(rows,P,old):
    ob={r['ma']:r for r in old['rows']};have={}
    for r in sorted(rows,key=lambda r:r['ma'].endswith('Z'),reverse=True):have[r['ma'].rstrip('Z')]=r
    for r in rows:
        r.update(dv=0.0,dvq=0.0,dvt=0.0,dvu='')
        o=ob.get(r['ma'])
        if o:
            for k in('est','giaTu'):
                if k in o and not r['gia']:r[k]=o[k]
        if r['g']=='posm' and not r['nganh']:r['nganh']='—'
    new=[]
    for ma,p in P.items():
        if ma in have:
            r=have[ma]
            if r['g']=='posm' or True:
                r['dvq']=p['q'];r['dv']=p['q']*r['quy'];r['dvt']=r['dv']*r['gia'];r['dvu']=p['u']
        else:new.append(ma)
    return new

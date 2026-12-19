import sys,json,collections;sys.path.insert(0,'/tmp/w')
from fund2 import dt,f
s=open('/home/claude/phapnv-kpi-thang-09/index.html',encoding='utf8').read();dec=json.JSONDecoder()
i0=s.index('window.LT_DATA=')+15;L,le=dec.raw_decode(s[i0:]);rows=L['rows']
def key(r):
    d=str(r[13]);return d[6:10]+d[3:5]+d[:2]+d[11:]
def compute(upto):
    by=collections.defaultdict(list)
    for r in dt:
        d=str(r[13])
        if d[3:5]=='12' and '08'<=d[:2]<=upto:by[str(r[16])].append(r)
    res={}
    for x in rows:
        rr=by.get(x['id'],[]);od=collections.defaultdict(float);ostat={};odate={}
        for r in rr:
            if r[37]=='N' and r[21] not in('Processed Meats','Beer','Home Care'):od[r[6]]+=f(r[32])
            ostat[r[6]]=r[12];odate[r[6]]=min(odate.get(r[6],'z'),key(r)) if False else (odate.get(r[6]) or key(r))
        allv=collections.defaultdict(float)
        for r in rr:
            if r[37]=='N':allv[r[6]]+=f(r[32])
        gift=[r for r in rr if r[23]=='97KM04232' and r[37]=='Y']
        q=[o for o,v in od.items() if v>=1e6]
        if q or gift:
            if gift:
                g=sorted(gift,key=key)[0];o=g[6]
            else:o=sorted(q,key=lambda o:odate[o])[0]
            d=odate[o]
            res[x['id']]={'st':'Đạt','ds':od.get(o,0),'tra':1 if gift else 0,'dtra':d[6:8]+'/'+d[4:6],'otra':o,'str':ostat[o]}
        elif rr and od:res[x['id']]={'st':'Chưa đủ','ds':max(od.values()),'tra':0}
        else:res[x['id']]={'st':'Chưa có đơn','ds':0,'tra':0}
    return res
if __name__=='__main__':
    res=compute('17');ok=collections.Counter()
    for x in rows:
        c=res[x['id']];ok['st']+=c['st']==x['st'];ok['ds']+=abs(c['ds']-x['ds'])<1;ok['tra']+=c['tra']==x['tra']
        if c['st']!=x['st'] and ok['p']<6:ok['p']+=1;print(x['id'],x['st'],x['ds'],c)
    print(ok,len(rows))

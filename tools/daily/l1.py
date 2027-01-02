import os
YR=os.environ.get('YR','2026');YM=os.environ.get('YM','2026-12')
import json,copy,pickle,sys
def f(x):
    if x=='' or x is None:return 0.0
    try:return float(x)
    except:return 0.0
def build_l1(S,O,upd,elapsed):
    N=copy.deepcopy(O)
    N['meta'].update(updated=upd+'/'+YR,elapsed=elapsed,progress=round(elapsed/N['meta']['workingDays'],4))
    K=S['KPI THÁNG'];kr={str(r[1]):r for r in K[5:] if r[1]}
    for r in N['reps']:
        k=kr.get(r['code'])
        if not k:continue
        g=lambda j:f(k[j])
        r.update(ct=g(9),th=g(10),cl=g(11),pct=g(12),mcp={'off':g(3),'on':g(4)},
          cmb={'off':[g(121),g(123),g(122),g(125)],'on':[g(126),g(128),g(127),g(130)],'nh':[g(131),g(133),g(132),g(135)]},
          hv={'tong':g(136),'nv2':g(137),'nv1':g(138),'dat':g(139),'nv2only':g(140),'nv1only':g(141),'zero':g(142),'ds_ct':g(154),'ds_th':g(155),'pct':g(156),'nvip':g(143),'nvipOK':g(144),'nvip2':g(148),'ntotal':g(153)},
          gk={'mi':[g(i) for i in range(84,91)],'ch':[g(i) for i in range(91,98)],'cf':[g(i) for i in range(98,105)],'gv':[g(i) for i in range(105,112)],'all':[g(i) for i in range(112,118)]})
    for r in N['fund']:
        k=kr.get(r['code'])
        if not k:continue
        g=lambda j:f(k[j])
        r.update(ct=g(9),th=g(10),mcp=[g(3),g(4),g(5)],act=[g(6),g(7),g(8)])
    M=S['MCP'];mr={str(r[0]):r for r in M[4:] if r[0]!=''}
    for c in N['cust']:
        r=mr.get(c['c'])
        if r:
            c['tgt']=f(r[19]);c['ds']=f(r[31]);c['m31']=f(r[31]);c['od']=f(r[41]);c['pc']=f(r[41])
    H=S['HỘI VIÊN'];hr={str(r[1]):r for r in H[3:] if r[1]!=''}
    for h in N['hv']:
        r=hr.get(h['c'])
        if not r:continue
        g=lambda j:f(r[j])
        h.update(grp=r[8],ct=g(9),th=g(10),m3=g(12),pct=g(14),lvl=g(15),nn=g(16),cs=g(17),kk=g(18),ch=g(19),b4=g(20),nv2=r[21],dsTT=g(22),kq=r[23],thuong=g(25),thieu=r[26],nv1=g(32),nv2f=g(33),dat=g(34),capW=r[45] if len(r)>45 else '',nOv=g(42),nNr=g(43),dsNo=g(44),
          cap=[[round(g(46+4*i)),round(g(47+4*i)),round(g(48+4*i))] for i in range(11)])
    T=S['TĂNG DOANH SỐ'];tr={str(r[0]):r for r in T[3:] if r[0]!=''}
    for c in N['gk']:
        r=tr.get(c['c'])
        if not r:continue
        g=lambda j:f(r[j])
        c.update(mi=[g(6),g(7),g(9),g(10)],hp=[g(11),g(12),g(14),g(15)],bi=[g(16),g(17),g(19),g(20)],gv=[g(21),g(22),g(24),g(25)],all=[g(26),g(27),g(29),g(30)])
    return N
def cmp(a,b,path='',out=None,tol=1e-6):
    out=out if out is not None else {}
    if isinstance(a,dict) and isinstance(b,dict):
        for k in set(a)|set(b):
            if k not in a or k not in b:out.setdefault(path+'/'+k,0);out[path+'/'+k]+=1;continue
            cmp(a[k],b[k],path+'/'+k,out)
    elif isinstance(a,list) and isinstance(b,list) and len(a)==len(b):
        for i,(x,y) in enumerate(zip(a,b)):cmp(x,y,path if path.count('[]')<1 and not isinstance(x,(int,float,str)) else path,out)  if False else cmp(x,y,path+'[]' if isinstance(x,(dict,list)) else path,out)
    elif isinstance(a,(int,float)) and isinstance(b,(int,float)):
        if abs(a-b)>tol*max(1,abs(a)):out[path]=out.get(path,0)+1
    elif a!=b:out[path]=out.get(path,0)+1
    return out
if __name__=='__main__':
    S=pickle.load(open('/tmp/w/S79.pkl','rb'));O=json.load(open('/tmp/w/old_T12.json'))
    N=build_l1(S['k7'],O,'17/12',15)
    for k in('meta','reps','fund','cust','hv','gk'):
        d=cmp(O[k],N[k],k);print(k,{a:b for a,b in d.items()} if d else 'MATCH')

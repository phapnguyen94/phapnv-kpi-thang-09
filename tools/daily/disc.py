import json,pickle,collections
S=pickle.load(open('/tmp/w/S79.pkl','rb'));O=json.load(open('/tmp/w/old_T12.json'))
K=S['k7']['KPI THÁNG']
rows={str(r[1]):r for r in K[5:] if r[1]}
def num(x):
    try:return float(x)
    except:return None
def leaves(o,p=()):
    if isinstance(o,dict):
        for k,v in o.items():yield from leaves(v,p+(k,))
    elif isinstance(o,list):
        for i,v in enumerate(o):yield from leaves(v,p+(i,))
    elif isinstance(o,(int,float)) and not isinstance(o,bool):yield p,float(o)
def disc(objs,key):
    # objs: {code: obj}; find col per leaf path
    cand={}
    for code,o in objs.items():
        r=rows.get(code)
        if not r:continue
        for p,v in leaves(o):
            cs={j for j,x in enumerate(r) if num(x) is not None and abs(num(x)-v)<=1e-6*max(1,abs(v))}
            cand[p]=cand.get(p,cs)&cs if p in cand else cs
    return cand
if __name__=='__main__':
    for nm in('reps','fund'):
        objs={x['code']:x for x in O[nm]}
        c=disc(objs,nm)
        print('==',nm)
        for p,cs in c.items():
            print(p,sorted(cs)[:6] if len(cs)<30 else 'many(%d)'%len(cs))

import json,pickle,collections
from l2 import n
def num(x):
    v=n(x);return v if v is not None else 0.0
def build_dp(T,pr,team='Nguyễn Văn Pháp'):
    out=[]
    for r in T[4:]:
        if r[0]=='' or r[4]=='' or str(r[12]) not in pr:continue
        isnum=n(r[13]) is not None and str(r[13]).strip()!=''
        tgt=num(r[13]);th=num(r[14]);el=1 if isnum else 0
        out.append({'prog':str(r[2]),'lvl':str(r[3]),'c':str(r[4]),'n':str(r[5]),'rep':r[12],'team':team,'visit':str(r[8]),'tgt':tgt,'th':th,'max':num(r[16]),'shots':num(r[18]),'ok':num(r[19]),'src':str(r[21]),'cap':num(r[17]),'six':1 if str(r[20])=='Đạt' else 0,'el':el,'thd':th*el,'tgd':tgt*el,'addr':str(r[6]),'ward':str(r[7])})
    return out
if __name__=='__main__':
    S=pickle.load(open('S79.pkl','rb'));O=json.load(open('old_T12.json'))
    pr={r['name'] for r in O['reps']}
    new=build_dp(S['k7']['T.Bày'],pr);old={(d['prog'],d['c']):d for d in O['dp']}
    c=collections.Counter();tot=0
    for d in new:
        o=old.get((d['prog'],d['c']))
        if not o:c['new_only']+=1;continue
        tot+=1
        for k in d:
            if d[k]!=o[k] and not(isinstance(d[k],float) and abs(d[k]-o[k])<1e-3):c[k]+=1
    print(len(new),tot,dict(c))

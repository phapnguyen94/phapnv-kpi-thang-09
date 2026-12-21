import json,pickle,collections,math
G=json.load(open('old_G.json'))
def f(x):
    try:return float(x)
    except:return 0.0
S=pickle.load(open('/tmp/w/S79.pkl','rb'));dt12=S['k9']['DT Onetech'][4:];n11=pickle.load(open('/tmp/w/n11.pkl','rb'))
def purchases(cut=99):
    t=collections.defaultdict(lambda:[0.0,0.0,0.0]);info={}
    for rs,c in((dt12,cut),(n11,99)):
        for x in rs:
            if x[23] in('03OT00545','03OT00547','03OT00558') and x[37]=='N' and int(str(x[13])[:2])<=c:
                k=str(x[16]);i=1 if x[23]=='03OT00558' else 0
                t[k][i]+=f(x[27])+(f(x[28])/f(x[26]) if f(x[26]) else 0);t[k][2]+=f(x[32])/1e6;info[k]=(x[17],x[18],x[3],x[47])
    return t,info
if __name__=='__main__':
    t,info=purchases()
    gk={g['ch'] for g in G}
    print('KH mua nhưng chưa có trong list:',len(set(t)-gk),'KH trong list ko mua:',len(gk-set(t)))
    ex=sorted(set(t)-gk)[:8];print([(k,t[k],info[k]) for k in ex])
    FL=lambda a,b:math.floor(a+1e-9)+math.floor(b+1e-9)
    print('g=1 & FL<1 (old):',sum(1 for g in G if g['g'] and FL(g['t250'],g['t500'])<1))
    print(collections.Counter(info[k][3][-14:] for k in info if k not in gk).most_common(5))

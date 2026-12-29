import collections,itertools,pickle
from fund2 import *
fx=O['fx']['reps']
bykey=collections.defaultdict(list)
for r in dt:
    bykey[(r[3],str(r[13])[:5])].append(r)
preds={}
prods={'all':lambda r:True,'tea':lambda r:r[22]=='Trà Búp Non Tea 365','chanh':lambda r:r[23] in('08TR00038','08TR00055'),'cof':lambda r:r[21]=='Coffee','cofvinaw':lambda r:r[21]=='Coffee'}
kms={'N':lambda r:r[37]=='N','Y':lambda r:r[37]=='Y','any':lambda r:True}
chs={'any':lambda r:True,'Off':lambda r:r[39]=='Kênh Off Premise','On':lambda r:r[39]=='Kênh On Premise'}
moq={'any':lambda r:True,'m56':lambda r:str(r[56])=='1.0','le4':lambda r:f(r[28])>=4,'ge1':lambda r:f(r[28])+f(r[27])>=1,'q4tot':lambda r:f(r[28])>=4 or f(r[27])>=1}
unit={'ord':lambda s:len({r[6] for r in s}),'pc':lambda s:len({r[16] for r in s}),'ln':len}
cands=[]
for a,b,c,d in itertools.product(prods,kms,chs,moq):
    cands.append((a,b,c,d))
sc=collections.defaultdict(lambda:[0,0]);tot=collections.Counter()
for o in fx:
    for d,v in o['days'].items():
        rs=bykey[(o['name'],d)]
        for cd in cands:
            a,b,c,dd=cd
            s=[r for r in rs if prods[a](r) and kms[b](r) and chs[c](r) and moq[dd](r)]
            for un,uf in unit.items():
                y=uf(s)
                for i in (1,2,3,4,5,6):
                    if v[i]>0:
                        k=(i,cd,un);sc[k][1]+=1
                        if y==v[i]:sc[k][0]+=1
for i in range(1,7):
    L=sorted(((x[0]/max(1,x[1]),x[1],k) for k,x in sc.items() if k[0]==i),reverse=True)[:3]
    print(i,L)

import sys,json,collections,itertools;sys.path.insert(0,'/tmp/w')
from fund2 import dt,f,O
s=open('/home/claude/phapnv-kpi-thang-09/index.html',encoding='utf8').read();dec=json.JSONDecoder()
T=dec.raw_decode(s[s.index('window.T12_DATA=')+16:])[0]
cust={c['c']:c for c in T['cust']};F=T['cmbf']
def brand(r):
    g=str(r[22])
    if 'Omachi' in g:return 'omachi'
    if g.startswith('Café Vinacafé'):return 'vina'
    if g.startswith('Nước tăng lực Wake up 247'):return 'wk'
    if g.startswith('Trà Búp Non'):return 'bup'
    return None
def orders(excl):
    od=collections.defaultdict(lambda:{'tot':0,'b4':0,'bev':0,'rep':None,'kh':None,'ch':None,'d':None,'rows':[]})
    for r in dt:
        if r[37]!='N' or str(r[13])[3:5]!='12':continue
        o=od[r[6]];o['rep']=r[3];o['kh']=str(r[16]);o['ch']=r[39];o['d']=str(r[13])[:2]
        v=f(r[35])
        if r[21] not in excl:o['tot']+=v
        if brand(r):o['b4']+=v
        if r[21]=='Refreshment Drinks':o['bev']+=v
        o['rows'].append(r)
    return od
if __name__=='__main__':
  for name,excl in(('noBeer',('Beer',)),('noBeerNut',('Beer','Nutrition')),('all',())):
    od=orders(excl)
    for sm in('floor','one'):
        res=collections.defaultdict(lambda:[0,0])
        for k,o in od.items():
            c=cust.get(o['kh'])
            if not c or 'off' not in c['prog'] or o['ch']!='Kênh Off Premise':continue
            if o['tot']>=800000 and o['b4']>=100000:
                res[o['rep']][0]+=1;res[o['rep']][1]+= min(2,int(o['tot']//800000)) if sm=='floor' else 1
        dd=sum(abs(res[r][0]-F[r]['off'][2]) for r in F);ds=sum(abs(res[r][1]-F[r]['off'][3]) for r in F)
        ex=sum(1 for r in F if res[r][1]==F[r]['off'][3])
        print(name,sm,'đơn lệch',dd,'suất lệch',ds,'suất khớp rep',ex,'/',len(F),'tổng',sum(v[0] for v in res.values()),sum(v[1] for v in res.values()),'file',sum(F[r]['off'][2] for r in F),sum(F[r]['off'][3] for r in F))

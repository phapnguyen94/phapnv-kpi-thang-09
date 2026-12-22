import sys,json,re,collections;sys.path.insert(0,'/tmp/w')
from mtn_apply import *
p=P
s=open(p,encoding='utf8').read();dec=json.JSONDecoder()
k='window.T12_DATA=';i=s.index(k)+len(k);T,e=dec.raw_decode(s[i:]);M=T['mtn']
run(M,write=True)
for rp in M['reps']:
    for m in rp['mix'].values():m['tv']=0;m['tx']=0
o=collections.defaultdict(lambda:collections.defaultdict(float));tea=collections.defaultdict(set);gor=collections.defaultdict(set)
for r in dt:
    if str(r[13])[3:5]!='12':continue
    d=str(r[13])[:2]
    if r[37]=='N':
        o[str(r[16])][d]+=f(r[32])
        if r[22]=='Trà Búp Non Tea 365':tea[str(r[16])].add(d)
    if r[37]=='Y' and r[23] in('03OT00547','08TL001'):
        g='on' if r[23]=='08TL001' else ('off' if r[39]=='Kênh Off Premise' else 'nh')
        gor[(str(r[16]),d,g)].add(r[6])
dsel=set(x['dd'] for x in M['days'])
cevk={(e_['c'],e_['d'][8:],e_['g']):e_ for e_ in T['cev']}
for kh in M['kh']:
    kh['o']={d:v for d,v in sorted(o[kh['c']].items()) if v>0 and d in dsel}
    kh['tea']=sorted(d for d in tea[kh['c']] if d in dsel)
    kh['cb']={}
for (c,d,g),e_ in cevk.items():pass
idx={kh['c']:kh for kh in M['kh']}
for (c,d,g),e_ in cevk.items():
    kh=idx.get(c)
    if kh and d in dsel:kh['cb'][d]=[len(gor.get((c,d,g),())) or 1,e_['q'],g]
print('day22 tổng Pháp',round(sum(r['day'].get('22',0) for r in M['reps'] if r['ss']=='Nguyễn Văn Pháp')/1e6,1),'tr; KH có đơn 18:',sum(1 for k_ in M['kh'] if k_['o'].get('22')),'cb18',sum(1 for k_ in M['kh'] if '22' in k_['cb']))
s=s[:i]+json.dumps(T,ensure_ascii=False,separators=(',',':'))+s[i+e:]
m=re.search(r'var B="(\d+)"',s);nb=str(int(m.group(1))+1);s=s.replace(m.group(0),'var B="%s"'%nb)
open(p,'w',encoding='utf8').write(s);open('/home/claude/phapnv-kpi-thang-09/version.json','w').write(json.dumps({"build":nb}));print(nb)

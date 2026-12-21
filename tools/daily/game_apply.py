import json,re,collections,pickle,sys
sys.path.insert(0,'/tmp/w')
from game_build import agg,rows
S=pickle.load(open('/tmp/w/S79.pkl','rb'))
p='/home/claude/phapnv-kpi-thang-09/index.html'
s=open(p,encoding='utf8').read();dec=json.JSONDecoder()
def span(k):
    i=s.index(k)+len(k);o,e=dec.raw_decode(s[i:]);return i,e,o
gi,ge,G=span('window.GAME_DATA=')
pbk,paid,ck,co=agg('BaoCaoCTtheoDon_9.xlsx',range(18,27))
oldkeys={g['ch'] for g in G}
extra=(set(pbk)|set(ck))-oldkeys
print('KH ngoài danh sách:',len(extra),list(extra)[:5])
tot=collections.Counter()
for g in G:
    k=g['ch'];u=pbk.get(k,set())|ck.get(k,set());ch=len(u)
    tra=max(len(paid.get(k,())),g['tra']);tra=min(tra,ch) if ch else tra
    don=max(len(co.get(k,())),len(pbk.get(k,())))
    new=(ch,tra,ch-tra,don,1 if ch else 0)
    old=(g['chai'],g['tra'],g['cho'],g['don'],g['g'])
    if new!=old:tot['changed']+=1
    g['chai'],g['tra'],g['cho'],g['don'],g['g']=new
print(tot,{k:sum(g[k] for g in G) for k in('chai','tra','cho','don','g')})
# PB_DATA
pi,pe,PB=span('window.PB_DATA=')
mcp={str(r[0]):r for r in S['k9']['MCP'][4:] if r[0]!=''}
gm={g['ch']:g for g in G}
oldpb={(x['ch'],x['ct']):x for x in PB}
team={}
for g in G:team[g['dd']]=g['ss']
new=[]
for x in rows('TraThuongPayBack_26.xlsx'):
    if str(x[1]).startswith('CSQT'):continue
    k=str(x[4]);ct=str(x[2]).replace('Tiêu điểm ','')
    o=oldpb.get((k,ct))
    if o:d=dict(o)
    else:
        g=gm.get(k);m=mcp.get(k);dd=g['dd'] if g else (m[12] if m else '');ss=g['ss'] if g else team.get(dd,'')
        d={'ch':k,'name':x[5] if not g else g['name'],'ct':ct,'ss':ss,'dd':dd}
    d['tien']=float(x[10] or 0);d['day']=str(x[24])[:10];new.append(d)
print(len(PB),'->',len(new),collections.Counter(d['ss'] for d in new),[d for d in new if not d['dd']][:3])
s=s[:pi]+json.dumps(new,ensure_ascii=False)+s[pi+pe:]
s=s[:gi]+json.dumps(G,ensure_ascii=False)+s[gi+ge:]
s=s.replace('GAME_META={ord:"19/12/2026",upd:"20/12/2026",from:"01/11/2026",ct:"19/12/2026"}','GAME_META={ord:"21/12/2026",upd:"21/12/2026",from:"01/11/2026",ct:"21/12/2026"}')
assert 'upd:"21/12/2026"' in s
m=re.search(r'var B="(\d+)"',s);nb=str(int(m.group(1))+1);s=s.replace(m.group(0),'var B="%s"'%nb)
open(p,'w',encoding='utf8').write(s);open('/home/claude/phapnv-kpi-thang-09/version.json','w').write(json.dumps({"build":nb}));print(nb)

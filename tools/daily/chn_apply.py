import sys,json,re,collections
sys.path.insert(0,'/tmp/w')
import chn_build as C
f=C.f
UP=int(sys.argv[1])
out=C.build(UP)
p='/home/claude/phapnv-kpi-thang-09/index.html';s=open(p,encoding='utf8').read();dec=json.JSONDecoder()
k='window.T12_DATA=';i=s.index(k)+len(k);T,e=dec.raw_decode(s[i:])
ward={c['c']:c.get('ward') or '—' for c in T['cust']}
keyf=lambda r:(ward.get(str(r[16]),None),r[3])
# per scope
A=collections.defaultdict(lambda:{k:[set(),0,0.0] for k in('all','xm','offall','off','on','meat','pcoff','pcon')})
dt=[r for r,ok in out]
for r,ok in out:
    kk=keyf(r)
    if kk[0] is None:continue
    ng=r[21];off='Off' in str(r[39]);xm=ng not in('Processed Meats','Beer');d=f(r[32]);kd=(str(r[16]),str(r[13])[:2]);a=A[kk];pos=f(r[32])>0
    if pos:
        a['all'][0].add(kd)
        if off:a['offall'][0].add(kd);a['pcoff'][0].add(kd)
        else:a['pcon'][0].add(kd)
    # lines: MOQ-ok for normal, raw for meat
    cnt=(1 if ok else 0) if ng!='Processed Meats' else (1 if pos else 0)
    a['all'][1]+=cnt;a['all'][2]+=d
    if off:a['offall'][1]+=cnt;a['offall'][2]+=d
    if xm:
        a['xm'][2]+=d
        if ok:a['xm'][0].add(kd);a['xm'][1]+=1
        sc='off' if off else 'on'
        a[sc][2]+=d
        if ok:a[sc][0].add(kd);a[sc][1]+=1
    if ng=='Processed Meats':
        a['meat'][2]+=d
        if pos:a['meat'][0].add(kd);a['meat'][1]+=1
miss=0;tot0=0
for o in T['ovW']:
    a=A.get((o['w'],o['rep']))
    if not a:
        o['chn']={k:[0,0,0.0] for k in('all','xm','offall','off','on','meat','pcoff','pcon')};miss+=1;continue
    o['chn']={k:[len(v[0]),v[1],v[2]] for k,v in a.items()}
# KH ngoài danh sách phường
lost=sum(1 for kk in A if kk not in {(o['w'],o['rep']) for o in T['ovW']});print('nhóm (phường,ĐDKD) không có trong ovW:',lost,'ovW trống:',miss)
tot=collections.Counter()
for o in T['ovW']:
    for k_ in('xm','meat','off'):tot[k_+'pc']+=o['chn'][k_][0];tot[k_+'ln']+=o['chn'][k_][1]
print({k:v for k,v in tot.items()},'LPPC xm',(tot["xmln"]/tot["xmpc"] if tot["xmpc"] else 0),'meat',(tot["meatln"]/tot["meatpc"] if tot["meatpc"] else 0))
s=s[:i]+json.dumps(T,ensure_ascii=False,separators=(',',':'))+s[i+e:]
s=s.replace("['all','xm','offall','off','on','meat'].forEach(k=>A.chn[k]=[0,0,0]);","['all','xm','offall','off','on','meat','pcoff','pcon'].forEach(k=>A.chn[k]=[0,0,0]);")
s=s.replace('<td class="gs">${N0(A.chn.offall[0])}</td><td>${N0(A.chn.on[0])}</td>','<td class="gs">${N0(A.chn.pcoff[0])}</td><td>${N0(A.chn.pcon[0])}</td>')
m=re.search(r'var B="(\d+)"',s);nb=str(int(m.group(1))+1);s=s.replace(m.group(0),'var B="%s"'%nb)
open(p,'w',encoding='utf8').write(s);open('/home/claude/phapnv-kpi-thang-09/version.json','w').write(json.dumps({"build":nb}));print(nb)

import sys,collections;sys.path.insert(0,'/tmp/w')
from rv_def import *
mq=S['k9']['MOQ']
grp={};sku2g={};sku_moq={}
for r in mq[4:]:
    if r[0]!='' and r[1]!='':
        grp[str(r[1]).strip()]=(f(r[2]),f(r[3]),str(r[4]).strip())
    if r[9]!='' and r[12]!='':sku2g[str(r[9]).strip()]=str(r[12]).strip()
# MOQ riêng SKU
for r in mq[4:]:
    if r[0]!='' and str(r[3]).strip() not in('','0','0.0'):pass
def lines_pc(rows):
    """rows: N lines of one day. returns per rep dict line count / set of KH with >=1 line đạt, using order-group MOQ"""
    og=collections.defaultdict(float);osk=collections.defaultdict(float)
    for r in rows:
        g=sku2g.get(str(r[23]).strip())
        if g and g in grp:
            unit=grp[g][2]
            q=f(r[27]) if unit=='Thùng' else f(r[28])+f(r[27])*f(r[26])
            og[(r[6],g)]+=q;osk[(r[6],str(r[23]).strip())]+=q
    line=collections.Counter();pc=collections.defaultdict(set);linem=collections.Counter();pcm=collections.defaultdict(set)
    for r in rows:
        if f(r[32])<=0:continue
        g=sku2g.get(str(r[23]).strip())
        ok=bool(g and g in grp)
        if g and g in grp:
            ok=og[(r[6],g)]>=grp[g][0]
            if ok and grp[g][1]>0:ok=osk[(r[6],str(r[23]).strip())]>=grp[g][1]
        if not ok:continue
        if r[21]=='Processed Meats':linem[r[3]]+=1;pcm[r[3]].add(str(r[16]))
        elif r[21]!='Beer':line[r[3]]+=1;pc[r[3]].add(str(r[16]))
    return line,pc,linem,pcm
if __name__=='__main__':
    rows=dayrows('17');line,pc,lm,pm=lines_pc(rows)
    code={r['name']:r['code'] for r in T['reps']};names=[r['name'] for r in T['reps'] if 'Pháp' in r['team']]
    res=collections.Counter()
    for n in names:
        b=blk[code[n]]
        res['line']+=line[n]==b[232];res['pc']+=len(pc[n])==b[231]
        lp=line[n]/len(pc[n]) if pc[n] else 0;res['lppc']+=abs(lp-f(b[233]))<1e-6
        lmv=lm[n]/len(pm[n]) if pm[n] else 0;res['lppcm']+=abs(lmv-f(b[234]))<1e-6
        if line[n]!=b[232]:print(n[:10],line[n],b[232],len(pc[n]),b[231])
    print(res)

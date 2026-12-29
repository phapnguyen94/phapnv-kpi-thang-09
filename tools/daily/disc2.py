import json,pickle,sys
sys.path.insert(0,'/tmp/w')
from disc import leaves,num
S=pickle.load(open('/tmp/w/S79.pkl','rb'));O=json.load(open('/tmp/w/old_T12.json'))
def run(listname,sheet,keyfn_old,keycol,hdr_row,data_start,maxshow=400,sub=None):
    sh=S['k7'][sheet];rows={}
    for r in sh[data_start:]:
        if len(r)>keycol and r[keycol]!='':rows[str(r[keycol]).strip()]=r
    cand={};n=0;miss=0
    for o in O[listname]:
        k=keyfn_old(o);r=rows.get(k)
        if r is None:miss+=1;continue
        n+=1
        for p,v in leaves({a:b for a,b in o.items() if (sub is None or a in sub)}):
            cs={j for j,x in enumerate(r) if num(x) is not None and abs(num(x)-v)<=1e-6*max(1,abs(v))}
            cand[p]=(cand[p]&cs) if p in cand else cs
    print(listname,sheet,'matched',n,'missing',miss)
    hdr=[str(x).replace('\n',' ')[:24] for x in sh[hdr_row]]
    for p,cs in cand.items():
        cs=sorted(cs)
        print(' ',p,[(j,hdr[j] if j<len(hdr) else '') for j in cs[:5]] if cs else 'NONE')
if __name__=='__main__':
    run('cust','MCP',lambda o:o['c'],0,3,4)

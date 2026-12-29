import json,pickle,sys
S=pickle.load(open('/tmp/w/S79.pkl','rb'));D=json.load(open('/tmp/w/old_D12.json'))
def n(x):
    if x=='' or x is None:return 0.0
    try:return float(x)
    except:return None
def disc(lst,sheet,keyold,keycol,hdr_row,start,skip=()):
    sh=S['k7'][sheet];rows={}
    for r in sh[start:]:
        if len(r)>keycol and r[keycol]!='':rows[str(r[keycol]).strip()]=r
    hdr=[str(x).replace('\n',' ')[:22] for x in sh[hdr_row]]
    cand={};miss=0;ex={}
    for o in D[lst]:
        r=rows.get(str(o[keyold]).strip())
        if r is None:miss+=1;continue
        for k,v in o.items():
            if k in skip or isinstance(v,(dict,list)) or isinstance(v,bool):continue
            if isinstance(v,(int,float)):cs={j for j,x in enumerate(r) if n(x) is not None and abs(n(x)-v)<=1e-6*max(1,abs(v))}
            elif v is None:cs={j for j,x in enumerate(r) if x==''}
            else:cs={j for j,x in enumerate(r) if str(x).strip()==str(v).strip()}
            cand[k]=cand[k]&cs if k in cand else cs
    print('==',lst,sheet,'miss',miss,'/',len(D[lst]))
    for k,cs in cand.items():print(' ',k,[(j,hdr[j]) for j in sorted(cs)[:3]] if cs else 'NONE', '(%d)'%len(cs) if len(cs)>3 else '')
if __name__=='__main__':
    disc('kpis','KPI THÁNG','code',1,4,5)
    disc('mbs','HỘI VIÊN','customerCode',1,2,3)
    disc('mcp','MCP','customerCode',0,3,4)

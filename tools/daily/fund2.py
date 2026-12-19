import json,pickle,collections
S=pickle.load(open('S79.pkl','rb'));O=json.load(open('old_T12.json'))
dt=[r for r in S['k9']['DT Onetech'][4:] if r[3]!='' ]
def f(x):
    try:return float(x)
    except:return 0.0
def day(r):
    s=str(r[13]);return s[3:5],s[:2]
def sel(r,upd='17'):
    m,d=day(r);return m=='12' and d<=upd and r[37]=='N'
def met(rs):
    return {'pc':len({r[16] for r in rs}),'lines':len(rs),'ds':sum(f(r[35]) for r in rs),'orders':len({r[6] for r in rs})}
def eq(a,b):return a['pc']==b['pc'] and a['lines']==b['lines'] and a['orders']==b['orders'] and abs(a['ds']-b['ds'])<1
if __name__=='__main__':
    print(collections.Counter(r[39] for r in dt).most_common(6),collections.Counter(r[21] for r in dt).most_common(12))
    print(collections.Counter(r[45] for r in dt if r[37]=='N').most_common(0))
    preds={'allx':lambda r:True,'noMeat':lambda r:r[21]!='Processed Meats','off':lambda r:r[39]=='Kênh Off Premise','on':lambda r:r[39]=='Kênh On Premise','offNoMeat':lambda r:r[39]=='Kênh Off Premise' and r[21]!='Processed Meats','offNoBeer':lambda r:r[39]=='Kênh Off Premise' and r[21]!='Beer'}
    for key in('all','xm','off','offa','on'):
        for pn,p in preds.items():
            ok=0
            for o in O['fund']:
                rs=[r for r in dt if r[3]==o['name'] and sel(r) and p(r)]
                if eq(met(rs),o[key]):ok+=1
            print(key,pn,ok,'/',len(O['fund']))

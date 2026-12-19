import json,pickle
def build_bn(d,old):
    def row(r):return list(r[3:45])+list(r[46:48])
    def cl(x):
        return [None if y=='' else y for y in x]
    reps=[{'code':r[0],'name':r[1],'ss':r[2],'v':row(r)} for r in d[3:35]]
    tot=[{'name':r[1],'ss':r[2],'v':row(r)} for r in d[35:38]]
    par=[[r[1],r[2]] for r in d[41:64]]
    return {'reps':reps,'tot':tot,'par':par,'ncol':old['ncol']}
if __name__=='__main__':
    S=pickle.load(open('/tmp/w/S79.pkl','rb'));B=json.load(open('/tmp/w/old_BN12.json'))
    N=build_bn(S['k7']['Bonus'],B)
    from l1 import cmp
    print(cmp(B,N,'bn') or 'MATCH')
    print(B['reps'][0]['v'][:5],N['reps'][0]['v'][:5],B['reps'][0]['v'][-6:],N['reps'][0]['v'][-6:])

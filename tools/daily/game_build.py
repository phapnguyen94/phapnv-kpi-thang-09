import json,glob,collections
from python_calamine import CalamineWorkbook as W
up='/mnt/user-data/uploads/'
def rows(n):return W.from_path(glob.glob(up+'*'+n)[0]).get_sheet_by_index(0).to_python()[3:]
def agg(ctfile,pbfiles):
    pbk=collections.defaultdict(set);paid=collections.defaultdict(set)
    for n in pbfiles:
        for x in rows('TraThuongPayBack_%d.xlsx'%n):
            if str(x[1]).startswith('CSQT'):
                pbk[str(x[4])].add(str(x[1]))
                if x[6]=='Đã trả thưởng':paid[str(x[4])].add(str(x[1]))
    ck=collections.defaultdict(set);co=collections.defaultdict(set)
    for x in rows(ctfile):
        if str(x[4]).startswith('CSQT'):ck[str(x[16])].add(x[4]);co[str(x[16])].add(x[1])
    return pbk,paid,ck,co
if __name__=='__main__':
    G={g['ch']:g for g in json.load(open('old_G.json'))}
    pbk,paid,ck,co=agg('BaoCaoCTtheoDon_6.xlsx',range(18,24))
    r=collections.Counter();bad=[]
    for k,g in G.items():
        ch=len(pbk.get(k,set())|ck.get(k,set()));d=max(len(co.get(k,())),len(pbk.get(k,())))
        r['don']+=g['don']==d
        if g['don']!=d and len(bad)<8:bad.append((k,g['don'],d,len(co.get(k,())),len(pbk.get(k,())),ch))
    print(r,bad)

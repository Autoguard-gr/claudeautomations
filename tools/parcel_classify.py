#!/usr/bin/env python3
"""PARCELCHASER: ταξινόμηση δεμάτων σε κατάστημα (C_A1) με προθεσμία 6 ημερών.
Χρήση: python3 tools/parcel_classify.py <aftersales.json>
Κωδικοί: C_W3 παραλαβή, C_A1 άφιξη κατάστημα, C_D2 αναμονή παραλαβής, C_A3 με διανομέα,
C_EA_AP άρνηση, C_EA_AS απών, C_EA_KS παραμονή με συνεννόηση, C_E1 επιστροφή, C_P1/C_W2/DELIVERED παράδοση."""
import json,sys,datetime
A=json.load(open(sys.argv[1]))
today=(datetime.datetime.utcnow()+datetime.timedelta(hours=2)).date()
def loc(ts): return datetime.datetime.fromisoformat(ts.replace('Z','+00:00'))+datetime.timedelta(hours=2)
SKIPLAST={'C_K8','C_H1','C_H2','C_A3','C_L1','C_EA_DP','C_EA_DA','C_EA_DD'}
for rel,s in sorted(A.items()):
    if rel in ('1328','1336','1343','1280'): continue
    st=sorted([(loc(t),m.split(' ')[0],m) for t,m in s['st']])
    codes=[c for _,c,_ in st]; a1=[x for x in st if x[1]=='C_A1']
    if not a1: continue
    arr=a1[-1][0].date(); dl=arr+datetime.timedelta(days=6)
    if dl.weekday()==6: dl-=datetime.timedelta(days=1)
    eve=dl-datetime.timedelta(days=1)
    if eve.weekday()==6: eve-=datetime.timedelta(days=1)
    fails=[c for c in codes if c in ('C_EA_AS','C_EA_AG','C_EA_LD','C_EA_KS')]
    last=st[-1][1]; r=[]
    if s['delivered'] or 'C_W2' in codes or 'C_P1' in codes or last.startswith('DELIVERED'): r.append('παραδόθηκε')
    if 'C_E1' in codes: r.append('ΕΠΙΣΤΡΟΦΗ')
    if (today-arr).days>=6 or today>dl: r.append(f'{(today-arr).days} ημ. από άφιξη')
    if last in SKIPLAST: r.append('τελευταία '+last)
    if not (last=='C_D2' or last.startswith('C_EA')): r.append('όχι στο κατάστημα ('+last+')')
    if len(fails)>=3: r.append(f'{len(fails)} αποτυχίες')
    if r and 'παραδόθηκε' in r: continue
    print('#'+rel,s['v'],'%.2f€'%(s['cod']/100),'άφιξη',arr,'προθεσμία',dl,'παραμονή',eve,'τελευταία',last,'| SKIP: '+', '.join(r) if r else '| ΥΠΟΨΗΦΙΟ PC')

#!/usr/bin/env python3
"""Φρέσκα δεδομένα Γενικής από AfterSales (northapi) για Autoguard.
Χρήση:  set -a; . <env με AS_BASE, AS_KEY>; set +a
        python3 tools/aftersales_fetch.py <ημέρες> <έξοδος.json>
Έξοδος: {relatedId: {v, cod (cents), zip, st[(time,msg)], delivered, returned, cancelled}}
Κλειδιά: από το πρόχειρο Gmail «[CONFIG] AFTERSALES API». ΠΟΤΕ στο repo."""
import json,subprocess,os,sys,time,datetime
B=os.environ['AS_BASE']; AG='9c76296e-eba0-4dee-871b-6cd57361713a'
days=int(sys.argv[1]) if len(sys.argv)>1 else 30
out_path=sys.argv[2] if len(sys.argv)>2 else 'aftersales.json'
def get(q):
    for _ in range(3):
        r=subprocess.run(['curl','-sS','-m','40','-H','Authorization: Bearer '+os.environ['AS_KEY'],'-H','Accept: application/json',B+'/shipment?'+q],capture_output=True,text=True)
        try: return json.loads(r.stdout)
        except Exception: time.sleep(2)
    raise SystemExit('AFTERSALES FAIL '+q)
today=(datetime.datetime.utcnow()+datetime.timedelta(hours=2)).date(); out={}
for i in range(days+1):
    day=today-datetime.timedelta(days=i)
    for p in range(1,40):
        sh=get(f'created_at={day}&page={p}')['data']['shipments']
        if not sh: break
        for s in sh:
            if s.get('integrationUuid')==AG and s['carrier']['slug']=='geniki_taxydromiki':
                out[s['relatedId']]=dict(v=s['tracking']['voucher_number'],cod=int(s['services']['codTotalInCents'] or 0),zip=s['recipient']['address']['zipcode'],
                    st=[(x['tracked_at'],x['message']) for x in s['tracking']['statuses']],
                    delivered=s.get('delivered_at'),returned=s.get('returned_at'),cancelled=s.get('cancelled_at'))
        time.sleep(0.4)
json.dump(out,open(out_path,'w'),ensure_ascii=False)
print('shipments',len(out))

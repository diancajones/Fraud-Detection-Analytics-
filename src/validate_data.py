import csv,json
from collections import Counter
from datetime import datetime
from decimal import Decimal
from generate_data import DATA,CHANNELS,FRAUD_COUNTS
def read(name):
    with (DATA/name).open(newline='',encoding='utf-8') as f: return list(csv.DictReader(f))
def validate():
    rows,accounts,labels=map(read,['transactions.csv','customer_accounts.csv','fraud_labels.csv']); ids=[r['transaction_id'] for r in rows]; amap={r['account_id']:r for r in accounts}; lm={r['transaction_id']:r for r in labels}; counts=Counter(r['channel'] for r in rows); fraud=Counter(r['scenario_type'] for r in labels if r['simulated_fraud_label']=='1'); stamps=[datetime.fromisoformat(r['timestamp_utc']) for r in rows]; rail={'unauthorized_ach':'ACH','unauthorized_wire':'WIRE','vendor_payment_fraud':'WIRE'}
    checks={'transaction_count':len(rows)==50000,'unique_ids':len(set(ids))==len(ids),'account_count':len(accounts)==len(amap)==2500,'no_blanks':all(all(r.values()) for r in rows+accounts+labels),'account_references':all(r['account_id'] in amap and all(r[k]==amap[r['account_id']][k] for k in ['customer_id','account_segment','home_country']) for r in rows),'positive_amounts':all(Decimal(r['amount_usd']).is_finite() and Decimal(r['amount_usd'])>0 for r in rows),'chronological_utc':all(t.year==2026 and t.utcoffset().total_seconds()==0 for t in stamps) and stamps==sorted(stamps),'channel_counts':counts==CHANNELS,'label_integrity':len(labels)==len(lm)==len(rows) and set(lm)==set(ids) and all(r['simulated_fraud_label'] in ('0','1') and (r['scenario_type']=='legitimate')==(r['simulated_fraud_label']=='0') for r in labels),'scenario_counts':fraud==FRAUD_COUNTS,'label_separation':all('simulated_fraud_label' not in r and 'scenario_type' not in r for r in rows),'payment_rail_consistency':all(rail.get(lm[r['transaction_id']]['scenario_type'],r['channel'])==r['channel'] for r in rows)}
    report={'transactions':len(rows),'accounts':len(accounts),'simulated_fraud':sum(fraud.values()),'legitimate':len(rows)-sum(fraud.values()),'channels':dict(counts),'fraud_scenarios':dict(fraud),'checks':checks,'passed':all(checks.values())}; (DATA/'validation_report.json').write_text(json.dumps(report,indent=2)+'\n'); print(json.dumps(report,indent=2)); assert report['passed']
if __name__=='__main__': validate()

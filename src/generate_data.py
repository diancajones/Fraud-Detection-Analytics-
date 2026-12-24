import csv, random
from datetime import datetime,timedelta,timezone
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/'data'
CHANNELS={'ACH':15000,'WIRE':10000,'DEBIT':10000,'CREDIT':7500,'ONLINE':5000,'OTHER':2500}
SCENARIOS=['unauthorized_ach','unauthorized_wire','account_takeover','duplicate_payment','identity_misuse','commercial_fraud','high_velocity','geographic_anomaly','unusual_amount','vendor_payment_fraud']
FRAUD_COUNTS=dict(zip(SCENARIOS,[1150,1050,950,450,700,800,500,350,450,600]))
def write_csv(name, fields, rows):
    with (DATA/name).open('w',newline='',encoding='utf-8') as f:
        w=csv.writer(f); w.writerow(fields); w.writerows(rows)
def generate():
    rng=random.Random(20261223); DATA.mkdir(exist_ok=True)
    accounts=[(f'ACC-{i:05}',f'CUST-{i:05}','commercial' if i%5==0 else 'consumer','2024-01-01','US',f'DEV-{i:05}') for i in range(1,2501)]
    channels=[c for c,n in CHANNELS.items() for _ in range(n)]; rng.shuffle(channels)
    positions=rng.sample(range(500,50000),sum(FRAUD_COUNTS.values())); scenarios=[s for s,n in FRAUD_COUNTS.items() for _ in range(n)]; rng.shuffle(scenarios); chosen=dict(zip(positions,scenarios))
    required={'unauthorized_ach':'ACH','unauthorized_wire':'WIRE','vendor_payment_fraud':'WIRE'}
    reserved={i for i,s in chosen.items() if s in required}
    for i,s in chosen.items():
        target=required.get(s)
        if target and channels[i]!=target:
            j=next(j for j,c in enumerate(channels) if c==target and j not in reserved and j not in chosen)
            channels[i],channels[j]=channels[j],channels[i]
    rows=[]; labels=[]; previous={}; start=datetime(2026,1,1,tzinfo=timezone.utc)
    for i,c in enumerate(channels):
        s=chosen.get(i,'legitimate'); acc=rng.choice(accounts[4::5] if s in ('commercial_fraud','vendor_payment_fraud') else accounts)
        if s=='duplicate_payment': acc=accounts[int(previous[c][2][4:])-1]
        if s=='high_velocity': acc=accounts[int(rows[-1][2][4:])-1]
        aid,cid,seg,_,home,dev=acc; tid=f'TXN-{i+1:06}'; stamp=start+timedelta(minutes=i*10)
        base={'ACH':240,'WIRE':1800,'DEBIT':65,'CREDIT':90,'ONLINE':160,'OTHER':100}[c]
        amt=max(1,round(rng.lognormvariate(0,.85)*base*(5 if seg=='commercial' else 1),2)); ben=f'{aid}-B{rng.randint(1,6):02}'; country=rng.choices(['US','CA','GB','DE'],[94,3,2,1])[0]
        if rng.random()<.07: ben=f'NEW-{i+1:06}'
        if s in ('unauthorized_ach','unauthorized_wire','vendor_payment_fraud','unusual_amount','commercial_fraud'):
            amt=round(amt*rng.uniform(1.5,6),2)
            if rng.random()<.7: ben=f'NEW-{i+1:06}'
        elif s in ('account_takeover','identity_misuse'):
            dev=f'ALT-{i+1:06}'
            if rng.random()<.5: ben=f'NEW-{i+1:06}'
        elif s=='geographic_anomaly': country=rng.choice(['GB','DE','JP','BR'])
        elif s=='duplicate_payment': amt=float(previous[c][6]); ben=previous[c][7]; country=previous[c][9]
        row=(tid,cid,aid,stamp.isoformat(),seg,c,f'{amt:.2f}',ben,home,country,dev,'completed'); rows.append(row); previous[c]=row; labels.append((tid,int(s!='legitimate'),s))
    write_csv('customer_accounts.csv',['account_id','customer_id','account_segment','open_date','home_country','device_id'],accounts)
    write_csv('transactions.csv',['transaction_id','customer_id','account_id','timestamp_utc','account_segment','channel','amount_usd','beneficiary_id','home_country','country_code','device_id','transaction_status'],rows)
    write_csv('fraud_labels.csv',['transaction_id','simulated_fraud_label','scenario_type'],labels)
if __name__=='__main__': generate()

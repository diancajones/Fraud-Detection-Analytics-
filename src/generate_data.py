"""Reproducible synthetic banking dataset. Python 3.10+, standard library only."""
import csv
import random
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
CHANNELS = {"ACH":15000,"WIRE":10000,"DEBIT":10000,"CREDIT":7500,"ONLINE":5000,"OTHER":2500}
SCENARIOS = ["unauthorized_ach","unauthorized_wire","account_takeover","duplicate_payment","identity_misuse","commercial_fraud","high_velocity","geographic_anomaly","unusual_amount","vendor_payment_fraud"]

def write_csv(path, fields, rows):
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(fields)
        w.writerows(rows)

def generate():
    rng = random.Random(20261223)
    DATA.mkdir(exist_ok=True)
    accounts = []
    for i in range(1,2501):
        segment = "commercial" if i % 5 == 0 else "consumer"
        accounts.append((f"ACC-{i:05}",f"CUST-{i:05}",segment,"2024-01-01","US",f"DEV-{i:05}"))
    channels = [c for c,n in CHANNELS.items() for _ in range(n)]
    rng.shuffle(channels)
    fraud_positions = rng.sample(range(50000),1000)
    scenarios = [SCENARIOS[i%10] for i in range(1000)]
    rng.shuffle(scenarios)
    labels_by_index = dict(zip(fraud_positions,scenarios))
    # Keep exact channel counts while making ACH/wire/vendor scenarios consistent with payment rail.
    required = {"unauthorized_ach":"ACH","unauthorized_wire":"WIRE","vendor_payment_fraud":"WIRE"}
    reserved = {i for i,s in labels_by_index.items() if s in required}
    available = {c:[i for i,x in enumerate(channels) if x==c and i not in reserved] for c in CHANNELS}
    used = set()
    for i,s in labels_by_index.items():
        target = required.get(s)
        if target and channels[i] != target:
            j = available[target].pop()
            while j in used or channels[j] != target:
                j = available[target].pop()
            channels[i],channels[j] = channels[j],channels[i]
            used.add(j)
    start = datetime(2026,1,1,tzinfo=timezone.utc)
    rows, labels = [], []
    previous = {}
    commercial = accounts[4::5]
    for i,channel in enumerate(channels):
        scenario = labels_by_index.get(i,"legitimate")
        acc = rng.choice(commercial if scenario in ("commercial_fraud","vendor_payment_fraud") else accounts)
        aid,cid,segment,_,home,device = acc
        txid = f"TXN-{i+1:06}"
        stamp = start + timedelta(minutes=i*10)
        scale = 5 if segment == "commercial" else 1
        base = {"ACH":240,"WIRE":1800,"DEBIT":65,"CREDIT":90,"ONLINE":160,"OTHER":100}[channel]
        amount = max(1,round(rng.lognormvariate(0,0.85)*base*scale,2))
        beneficiary = f"{aid}-B{rng.randint(1,6):02}"
        country = rng.choices(["US","CA","GB","DE"],[94,3,2,1])[0]
        new = rng.random()<0.07
        if new: beneficiary = f"NEW-{i+1:06}"
        if scenario in ("unauthorized_ach","unauthorized_wire","vendor_payment_fraud","unusual_amount","commercial_fraud"):
            amount = round(amount*rng.uniform(1.5,6),2)
            if rng.random()<0.7:
                beneficiary = f"NEW-{i+1:06}"
        elif scenario in ("account_takeover","identity_misuse"):
            device = f"ALT-{i+1:06}"
            if rng.random()<0.5: beneficiary = f"NEW-{i+1:06}"
        elif scenario == "geographic_anomaly":
            country = rng.choice(["GB","DE","JP","BR"])
        elif scenario == "duplicate_payment" and (aid,channel) in previous:
            amount,beneficiary,country = previous[(aid,channel)]
        elif scenario == "high_velocity" and rows:
            prior = rows[-1]
            aid,cid,segment,device = prior[2],prior[1],prior[4],prior[10]
        # Simulated labels describe intended scenario, not a verified crime.
        rows.append((txid,cid,aid,stamp.isoformat(),segment,channel,f"{amount:.2f}",beneficiary,home,country,device,"completed"))
        previous[(aid,channel)] = (amount,beneficiary,country)
        labels.append((txid,int(scenario!="legitimate"),scenario))
    write_csv(DATA/"customer_accounts.csv",["account_id","customer_id","account_segment","open_date","home_country","device_id"],accounts)
    write_csv(DATA/"transactions.csv",["transaction_id","customer_id","account_id","timestamp_utc","account_segment","channel","amount_usd","beneficiary_id","home_country","country_code","device_id","transaction_status"],rows)
    write_csv(DATA/"fraud_labels.csv",["transaction_id","simulated_fraud_label","scenario_type"],labels)
    print("Generated 50,000 transactions, 2,500 accounts and 50,000 separate labels.")

if __name__ == "__main__":
    generate()

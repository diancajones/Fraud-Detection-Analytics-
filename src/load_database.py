"""Portfolio-only MySQL import utility; no employer data or credentials.

Run sql/schema.sql in MySQL first. Install mysql-connector-python.
Set MYSQL_USER and optionally MYSQL_HOST / MYSQL_PORT; password prompted.
Existing rows are not overwritten. Use a dedicated empty portfolio database.
"""
import csv
import os
from datetime import datetime, timezone
from decimal import Decimal
from getpass import getpass
from pathlib import Path
import mysql.connector

DATA = Path(__file__).resolve().parents[1] / "data"
ACCOUNT_FIELDS = ("account_id","customer_id","account_segment","open_date","home_country","device_id")
TRANSACTION_FIELDS = ("transaction_id","customer_id","account_id","timestamp_utc","account_segment","channel","amount_usd","beneficiary_id","home_country","country_code","device_id","transaction_status")

def load():
    db = mysql.connector.connect(host=os.getenv("MYSQL_HOST","localhost"),port=int(os.getenv("MYSQL_PORT","3306")),user=os.environ["MYSQL_USER"],password=getpass("MySQL password: "),database="fraud_portfolio",autocommit=False)
    try:
        cur = db.cursor()
        for table in ("accounts","transactions"):
            cur.execute(f"SELECT COUNT(*) FROM {table}")
            if cur.fetchone()[0]:
                raise ValueError("Import requires empty portfolio tables; existing data preserved.")
        with (DATA/"customer_accounts.csv").open(newline="",encoding="utf-8") as f:
            accounts = [tuple(r[k] for k in ACCOUNT_FIELDS) for r in csv.DictReader(f)]
        if len(accounts)!=2500: raise ValueError("Unexpected account count")
        cur.executemany("INSERT INTO accounts ("+",".join(ACCOUNT_FIELDS)+") VALUES ("+",".join(["%s"]*6)+")",accounts)
        count=0
        batch=[]
        statement="INSERT INTO transactions ("+",".join(TRANSACTION_FIELDS)+") VALUES ("+",".join(["%s"]*12)+")"
        with (DATA/"transactions.csv").open(newline="",encoding="utf-8") as f:
            for r in csv.DictReader(f):
                amount=Decimal(r["amount_usd"])
                if not amount.is_finite() or amount<=0 or amount!=amount.quantize(Decimal("0.01")): raise ValueError("Invalid amount")
                stamp=datetime.fromisoformat(r["timestamp_utc"])
                if stamp.tzinfo is None: raise ValueError("Timestamp must include timezone")
                r["timestamp_utc"]=stamp.astimezone(timezone.utc).replace(tzinfo=None)
                r["amount_usd"]=amount
                batch.append(tuple(r[k] for k in TRANSACTION_FIELDS))
                if len(batch)==1000:
                    cur.executemany(statement,batch); count+=len(batch); batch=[]
            if batch: cur.executemany(statement,batch); count+=len(batch)
        if count!=50000: raise ValueError("Unexpected transaction count")
        cur.execute("SELECT COUNT(*) FROM transactions t JOIN accounts a ON t.account_id=a.account_id WHERE t.customer_id<>a.customer_id OR t.account_segment<>a.account_segment OR t.home_country<>a.home_country")
        if cur.fetchone()[0]: raise ValueError("Account consistency failure")
        db.commit()
        print(f"Imported {len(accounts):,} accounts and {count:,} transactions into MySQL.")
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()

if __name__=="__main__":
    load()

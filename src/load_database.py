"""Portfolio-only utility: import synthetic CSVs into SQLite, not a Bank of America tool."""
import csv
import sqlite3
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"

def load():
    target = DATA / "banking.sqlite"
    temporary = DATA / "banking.tmp.sqlite"
    temporary.unlink(missing_ok=True)
    try:
        with sqlite3.connect(temporary) as db:
            db.executescript((ROOT / "sql/schema.sql").read_text())
            with (DATA / "customer_accounts.csv").open(newline="", encoding="utf-8") as f:
                db.executemany("INSERT INTO accounts VALUES (?,?,?,?,?,?)", (tuple(r[k] for k in ("account_id","customer_id","account_segment","open_date","home_country","device_id")) for r in csv.DictReader(f)))
            with (DATA / "transactions.csv").open(newline="", encoding="utf-8") as f:
                def records():
                    for r in csv.DictReader(f):
                        cents = Decimal(r["amount_usd"]) * 100
                        if not cents.is_finite() or cents != cents.to_integral_value():
                            raise ValueError("Invalid currency precision")
                        yield (r["transaction_id"],r["customer_id"],r["account_id"],r["timestamp_utc"],r["account_segment"],r["channel"],int(cents),r["beneficiary_id"],r["home_country"],r["country_code"],r["device_id"],r["transaction_status"])
                db.executemany("INSERT INTO transactions VALUES (?,?,?,?,?,?,?,?,?,?,?,?)", records())
            assert db.execute("SELECT COUNT(*) FROM accounts").fetchone()[0] == 2500
            assert db.execute("SELECT COUNT(*) FROM transactions").fetchone()[0] == 50000
            assert not db.execute("PRAGMA foreign_key_check").fetchall()
            assert db.execute("PRAGMA integrity_check").fetchone()[0] == "ok"
        db.close()
        temporary.replace(target)
        print("Database imported: 2,500 accounts; 50,000 transactions.")
    except Exception:
        temporary.unlink(missing_ok=True)
        raise

if __name__ == "__main__":
    load()

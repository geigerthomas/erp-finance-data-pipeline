import csv
import uuid
import random
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "raw" / "raw_postings.csv"
OUT.parent.mkdir(parents=True, exist_ok=True)

random.seed(7)

COST_CENTERS = [
    ("CC100", "Sales"),
    ("CC200", "Marketing"),
    ("CC300", "Operations"),
    ("CC400", "IT"),
    ("CC500", "Admin"),
]

GL_ACCOUNTS = [
    ("4000", "Revenue - Product Sales", "REVENUE"),
    ("4010", "Revenue - Services", "REVENUE"),
    ("5000", "COGS - Materials", "COGS"),
    ("5010", "COGS - Fulfillment", "COGS"),
    ("6000", "OPEX - Salaries", "OPEX"),
    ("6010", "OPEX - Rent", "OPEX"),
    ("6020", "OPEX - Software", "OPEX"),
    ("7000", "OPEX - Travel", "OPEX"),
]

COUNTERPARTIES = ["Customer A", "Customer B", "Vendor X", "Vendor Y", "Marketplace Z"]

def daterange(start: date, end: date):
    cur = start
    while cur <= end:
        yield cur
        cur += timedelta(days=1)

def main(num_docs: int = 3000, start: date = date(2026, 1, 1), end: date = date(2026, 3, 31)):
    days = list(daterange(start, end))

    rows = []
    for i in range(1, num_docs + 1):
        doc = f"DOC-2026-{i:05d}"
        cc = random.choice(COST_CENTERS)[0]
        posting_date = random.choice(days)

        rev_acc = random.choice([a for a in GL_ACCOUNTS if a[2] == "REVENUE"])[0]
        cogs_or_opex = random.choice([a for a in GL_ACCOUNTS if a[2] in ("COGS", "OPEX")])[0]

        amount = round(random.uniform(200, 5000), 2)
        counterparty = random.choice(COUNTERPARTIES)

        rows.append({
            "posting_id": str(uuid.uuid4()),
            "posting_date": posting_date.isoformat(),
            "document_no": doc,
            "cost_center_code": cc,
            "gl_account_code": rev_acc,
            "dc_flag": "C",
            "amount": f"{amount:.2f}",
            "counterparty": counterparty,
            "booking_text": "Revenue booking"
        })
        rows.append({
            "posting_id": str(uuid.uuid4()),
            "posting_date": posting_date.isoformat(),
            "document_no": doc,
            "cost_center_code": cc,
            "gl_account_code": cogs_or_opex,
            "dc_flag": "D",
            "amount": f"{amount:.2f}",
            "counterparty": counterparty,
            "booking_text": "Cost booking"
        })

    cols = ["posting_id","posting_date","document_no","cost_center_code","gl_account_code","dc_flag","amount","counterparty","booking_text"]
    with OUT.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)

    print(f"✅ Generated {len(rows)} postings ({num_docs} documents) -> {OUT}")

if __name__ == "__main__":
    main()
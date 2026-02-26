import os
import csv
from pathlib import Path
import psycopg2
from psycopg2.extras import execute_values

ROOT = Path(__file__).resolve().parents[1]
CSV_PATH = ROOT / "data" / "raw" / "raw_postings.csv"

PG_HOST = os.getenv("PG_HOST", "postgres")
PG_PORT = int(os.getenv("PG_PORT", "5432"))
PG_DB   = os.getenv("PG_DB", "pipeline_db")
PG_USER = os.getenv("PG_USER", "pipeline_user")
PG_PASS = os.getenv("PG_PASS", "pipeline_pass")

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

def main():
    if not CSV_PATH.exists():
        raise FileNotFoundError(f"CSV not found: {CSV_PATH}")

    conn = psycopg2.connect(host=PG_HOST, port=PG_PORT, dbname=PG_DB, user=PG_USER, password=PG_PASS)
    conn.autocommit = False

    try:
        with conn.cursor() as cur:
            cur.execute("TRUNCATE TABLE raw_postings;")
            cur.execute("TRUNCATE TABLE dim_cost_centers;")
            cur.execute("TRUNCATE TABLE dim_gl_accounts;")

            execute_values(
                cur,
                "INSERT INTO dim_cost_centers(cost_center_code,cost_center_name) VALUES %s",
                COST_CENTERS
            )
            execute_values(
                cur,
                "INSERT INTO dim_gl_accounts(gl_account_code,gl_account_name,gl_group) VALUES %s",
                GL_ACCOUNTS
            )

        with CSV_PATH.open("r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            rows = []
            for r in reader:
                rows.append((
                    r["posting_id"],
                    r["posting_date"],
                    r["document_no"],
                    r["cost_center_code"],
                    r["gl_account_code"],
                    r["dc_flag"],
                    float(r["amount"]),
                    r.get("counterparty") or None,
                    r.get("booking_text") or None,
                ))

        with conn.cursor() as cur:
            execute_values(
                cur,
                """
                INSERT INTO raw_postings(
                  posting_id, posting_date, document_no, cost_center_code, gl_account_code,
                  dc_flag, amount, counterparty, booking_text
                ) VALUES %s
                """,
                rows,
                page_size=2000
            )

        conn.commit()
        print(f"✅ Loaded raw_postings: {len(rows)} rows")

    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()

if __name__ == "__main__":
    main()
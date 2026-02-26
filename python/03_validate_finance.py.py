import os
import psycopg2

PG_HOST = os.getenv("PG_HOST", "postgres")
PG_PORT = int(os.getenv("PG_PORT", "5432"))
PG_DB   = os.getenv("PG_DB", "pipeline_db")
PG_USER = os.getenv("PG_USER", "pipeline_user")
PG_PASS = os.getenv("PG_PASS", "pipeline_pass")

def main():
    conn = psycopg2.connect(host=PG_HOST, port=PG_PORT, dbname=PG_DB, user=PG_USER, password=PG_PASS)
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT COUNT(*) FROM raw_postings;")
            n = cur.fetchone()[0]
            if n == 0:
                raise RuntimeError("raw_postings is empty")

            cur.execute("""
                SELECT document_no,
                       SUM(CASE WHEN dc_flag='D' THEN amount ELSE 0 END) AS debit_sum,
                       SUM(CASE WHEN dc_flag='C' THEN amount ELSE 0 END) AS credit_sum
                FROM raw_postings
                GROUP BY document_no
                HAVING ABS(
                    SUM(CASE WHEN dc_flag='D' THEN amount ELSE 0 END)
                    - SUM(CASE WHEN dc_flag='C' THEN amount ELSE 0 END)
                ) > 0.001
                LIMIT 5;
            """)
            bad = cur.fetchall()
            if bad:
                raise RuntimeError(f"Double-entry mismatch in documents (sample): {bad}")

            print(f"✅ Finance validation passed. raw_postings rows={n}")

    finally:
        conn.close()

if __name__ == "__main__":
    main()
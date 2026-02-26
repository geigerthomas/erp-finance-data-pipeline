CREATE TABLE IF NOT EXISTS dim_cost_centers (
  cost_center_code TEXT PRIMARY KEY,
  cost_center_name TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS dim_gl_accounts (
  gl_account_code TEXT PRIMARY KEY,
  gl_account_name TEXT NOT NULL,
  gl_group TEXT NOT NULL CHECK (gl_group IN ('REVENUE','COGS','OPEX','OTHER'))
);

CREATE TABLE IF NOT EXISTS raw_postings (
  posting_id TEXT PRIMARY KEY,
  posting_date DATE NOT NULL,
  document_no TEXT NOT NULL,
  cost_center_code TEXT NOT NULL REFERENCES dim_cost_centers(cost_center_code),
  gl_account_code TEXT NOT NULL REFERENCES dim_gl_accounts(gl_account_code),
  dc_flag TEXT NOT NULL CHECK (dc_flag IN ('D','C')),
  amount NUMERIC(14,2) NOT NULL CHECK (amount >= 0),
  counterparty TEXT,
  booking_text TEXT
);

CREATE INDEX IF NOT EXISTS idx_raw_postings_date ON raw_postings(posting_date);
CREATE INDEX IF NOT EXISTS idx_raw_postings_cc   ON raw_postings(cost_center_code);
CREATE INDEX IF NOT EXISTS idx_raw_postings_gl   ON raw_postings(gl_account_code);
CREATE INDEX IF NOT EXISTS idx_raw_postings_doc  ON raw_postings(document_no);
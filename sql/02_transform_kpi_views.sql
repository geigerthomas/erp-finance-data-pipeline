CREATE OR REPLACE VIEW vw_cost_center_report_monthly AS
SELECT
  date_trunc('month', posting_date)::date AS month,
  p.cost_center_code,
  cc.cost_center_name,
  SUM(CASE WHEN a.gl_group='REVENUE' AND p.dc_flag='C' THEN p.amount ELSE 0 END) AS revenue,
  SUM(CASE WHEN a.gl_group='COGS' AND p.dc_flag='D' THEN p.amount ELSE 0 END) AS cogs,
  SUM(CASE WHEN a.gl_group='OPEX' AND p.dc_flag='D' THEN p.amount ELSE 0 END) AS opex,
  SUM(CASE WHEN a.gl_group='REVENUE' AND p.dc_flag='C' THEN p.amount ELSE 0 END)
  - SUM(CASE WHEN a.gl_group='COGS' AND p.dc_flag='D' THEN p.amount ELSE 0 END) AS contribution_margin,
  SUM(CASE WHEN a.gl_group='REVENUE' AND p.dc_flag='C' THEN p.amount ELSE 0 END)
  - SUM(CASE WHEN a.gl_group IN ('COGS','OPEX') AND p.dc_flag='D' THEN p.amount ELSE 0 END) AS ebit
FROM raw_postings p
JOIN dim_cost_centers cc ON cc.cost_center_code = p.cost_center_code
JOIN dim_gl_accounts a   ON a.gl_account_code   = p.gl_account_code
GROUP BY 1,2,3;

CREATE OR REPLACE VIEW vw_pnl_monthly AS
SELECT
  month,
  SUM(revenue) AS revenue,
  SUM(cogs) AS cogs,
  SUM(opex) AS opex,
  SUM(contribution_margin) AS contribution_margin,
  SUM(ebit) AS ebit
FROM vw_cost_center_report_monthly
GROUP BY month;
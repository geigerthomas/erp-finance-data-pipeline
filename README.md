ERP / Finance Data Pipeline

    Project Overview:
        This project implements an ERP-inspired finance data pipeline.
        Simulated accounting postings are generated, stored in PostgreSQL, transformed into KPI views, and orchestrated using Apache Airflow.
        The focus is on realistic financial modeling rather than generic demo analytics.

    Goal:
        - Build a finance-oriented ETL pipeline
        - Model accounting postings with cost centers and GL accounts
        - Compute business KPIs (Revenue, COGS, OPEX, Contribution Margin, EBIT)
        - Orchestrate the process using Airflow
        - Validate financial integrity (Double-entry logic)

    Tech Stack:
        - Python 
        - PostgreSQL 
        - Apache Airflow 
        - Docker Compose 
        - SQL

    Data Model:
        Fact Table:
            - posting_date
            - document_no
            - cost_center_code
            - gl_account_code
            - dc_flag (Debit/Credit)
            - amount

        Dimensions:
            - dim_cost_centers
            - dim_gl_accounts

    Pipeline:
        1. create_tables_finance
        2. generate_postings_csv
        3. load_postings_to_postgres
        4. transform_kpi_views
        5. validate_finance_rules

    Key Business Insights:
        KPIs derived from account grouping:
            - Revenue (credits on REVENUE accounts)
            - COGS (debits on COGS accounts)
            - OPEX (debits on OPEX accounts)
            - Contribution Margin = Revenue – COGS
            - EBIT = Revenue – COGS – OPEX

    Recommendations:
        The pipeline enforces double-entry accounting logic:
            Debit sum = Credit sum per document.
            This ensures accounting consistency.

    How to Run:
        - Start services
        - Open Airflow
        - Trigger DAG
        - Run the pipeline

    Project Structure:
        project-07-erp-finance-pipeline/
        ├─ dags/
        ├─ python/
        ├─ sql/
        ├─ data/
        └─ docker-compose.yml

    What This Project Demonstrates:
        - ERP-style financial data modeling
        - Finance KPI transformation logic
        - Airflow orchestration
        - Reproducible containerized setup
        - Business-aware validation rules

    Next Steps:
        Incremental loading strategy
        Extended data quality checks
        Monitoring & alerting integration
        Cloud deployment version
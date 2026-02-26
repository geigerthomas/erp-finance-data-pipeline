from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.bash import BashOperator

default_args = {
    "owner": "you",
    "retries": 2,
    "retry_delay": timedelta(minutes=2),
}

ENV = {
    "PG_HOST": "postgres",
    "PG_PORT": "5432",
    "PG_DB": "pipeline_db",
    "PG_USER": "pipeline_user",
    "PG_PASS": "pipeline_pass",
}

with DAG(
    dag_id="p7_erp_finance_pipeline",
    default_args=default_args,
    start_date=datetime(2026, 1, 1),
    schedule_interval=None, 
    catchup=False,
    tags=["project7", "finance", "erp", "airflow", "postgres"],
) as dag:

    create_tables = BashOperator(
        task_id="create_tables_finance",
        bash_command=(
            "PGPASSWORD=pipeline_pass psql "
            "-h postgres -U pipeline_user -d pipeline_db "
            "-f /opt/airflow/sql/01_create_tables_finance.sql"
        ),
    )

    generate_postings = BashOperator(
        task_id="generate_postings_csv",
        bash_command="python /opt/airflow/python/01_generate_postings.py",
    )

    load_postings = BashOperator(
        task_id="load_postings_to_postgres",
        bash_command="python /opt/airflow/python/02_load_postings_to_postgres.py",
        env=ENV,
    )

    transform_views = BashOperator(
        task_id="transform_kpi_views",
        bash_command=(
            "PGPASSWORD=pipeline_pass psql "
            "-h postgres -U pipeline_user -d pipeline_db "
            "-f /opt/airflow/sql/02_transform_kpi_views.sql"
        ),
    )

    validate_finance = BashOperator(
        task_id="validate_finance_rules",
        bash_command="python /opt/airflow/python/03_validate_finance.py",
        env=ENV,
    )

    create_tables >> generate_postings >> load_postings >> transform_views >> validate_finance
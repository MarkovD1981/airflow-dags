"""DAG: ежедневный dbt run + test для dbt-sales и dbt-customers."""
from datetime import datetime, timedelta

from airflow import DAG
from airflow.operators.bash import BashOperator
from utils.dbt_helpers import (
    DBT_CUSTOMERS_DIR,
    DBT_SALES_DIR,
    dbt_run_cmd,
    dbt_test_cmd,
)

default_args = {
    "owner": "data-eng",
    "depends_on_past": False,
    "email_on_failure": False,
    "email_on_retry": False,
    "retries": 2,
    "retry_delay": timedelta(minutes=5),
}

with DAG(
    dag_id="dbt_sales_customers_daily",
    description="Daily dbt run + test for dbt-sales and dbt-customers",
    default_args=default_args,
    start_date=datetime(2026, 12, 1),
    schedule="0 3 * * *",  # каждый день в 03:00
    catchup=False,
    tags=["dbt", "sales", "customers"],
) as dag:

    dbt_sales_run = BashOperator(
        task_id="dbt_sales_run",
        bash_command=dbt_run_cmd(DBT_SALES_DIR),
    )

    dbt_sales_test = BashOperator(
        task_id="dbt_sales_test",
        bash_command=dbt_test_cmd(DBT_SALES_DIR),
    )

    dbt_customers_run = BashOperator(
        task_id="dbt_customers_run",
        bash_command=dbt_run_cmd(DBT_CUSTOMERS_DIR),
    )

    dbt_customers_test = BashOperator(
        task_id="dbt_customers_test",
        bash_command=dbt_test_cmd(DBT_CUSTOMERS_DIR),
    )

    dbt_sales_run >> dbt_sales_test
    dbt_customers_run >> dbt_customers_test

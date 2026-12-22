"""Общие helpers для DAG'ов dbt."""
import os

DBT_SALES_DIR = os.getenv("DBT_SALES_DIR", "/opt/dbt/dbt-sales/dbt")
DBT_CUSTOMERS_DIR = os.getenv("DBT_CUSTOMERS_DIR", "/opt/dbt/dbt-customers/dbt")
DBT_TARGET = os.getenv("DBT_TARGET", "dev")


def dbt_run_cmd(project_dir: str, target: str = DBT_TARGET) -> str:
    return f"cd {project_dir} && dbt run --profiles-dir . --target {target}"


def dbt_test_cmd(project_dir: str, target: str = DBT_TARGET) -> str:
    return f"cd {project_dir} && dbt test --profiles-dir . --target {target}"

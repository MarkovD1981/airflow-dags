"""Проверка, что DAG'и валидны: нет циклов, есть задачи, нет ошибок импорта."""
from airflow.models import DagBag


def test_dagbag_imports():
    dagbag = DagBag("dags", include_examples=False)
    assert not dagbag.import_errors, f"Import errors: {dagbag.import_errors}"
    assert len(dagbag.dags) > 0, "No DAGs found"


def test_dbt_sales_customers_dag_exists():
    dagbag = DagBag("dags", include_examples=False)
    assert "dbt_sales_customers_daily" in dagbag.dags


def test_dbt_sales_customers_dag_tasks():
    dagbag = DagBag("dags", include_examples=False)
    dag = dagbag.dags["dbt_sales_customers_daily"]
    task_ids = {t.task_id for t in dag.tasks}
    assert "dbt_sales_run" in task_ids
    assert "dbt_sales_test" in task_ids
    assert "dbt_customers_run" in task_ids
    assert "dbt_customers_test" in task_ids

# airflow-dags

DAG'и для запуска dbt-проектов (`dbt-sales`, `dbt-customers`) по расписанию.

## Структура

- `dags/` — DAG'и
- `dags/utils/` — общие helpers
- `tests/` — проверка DAG'ов (dagbag, tasks)

## DAG'и

- `dbt_sales_customers_daily` — ежедневный `dbt run` + `dbt test` для `dbt-sales` и `dbt-customers` (03:00)

## Локальная разработка

```bash
cd ~/work/airflow-dags
cp .env.example .env
make install
make lint
make test
Интеграция с Airflow
DAG'и монтируются в контейнер Airflow:

yaml
# infra/docker-compose.dev.yaml
volumes:
  - ../airflow-dags/dags:/opt/airflow/dags:ro
Или через Helm (для прода):

yaml
# infra/helm/airflow/values.yaml
dags:
  gitSync:
    enabled: true
    repo: "https://github.com/MarkovD1981/airflow-dags.git"
    branch: main
    subPath: "dags"
text

---

## 7. Подключить DAG'и к Airflow (dev)

В `~/work/infra/docker-compose.dev.yaml` у сервиса `airflow` замени:

```yaml
    volumes:
      - ./dags:/opt/airflow/dags:ro
на:

yaml
    volumes:
      - ../airflow-dags/dags:/opt/airflow/dags:ro
И добавь монтирование dbt-проектов внутрь контейнера Airflow (чтобы BashOperator мог запускать dbt):

yaml
    volumes:
      - ../airflow-dags/dags:/opt/airflow/dags:ro
      - ../dbt-sales:/opt/dbt/dbt-sales:ro
      - ../dbt-customers:/opt/dbt/dbt-customers:ro

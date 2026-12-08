from datetime import datetime, timedelta

from airflow import DAG
from airflow.operators.bash import BashOperator
from airflow.operators.python import PythonOperator


def run_ingest(**context):
    print("BFI returns ingest सुरु...")
    # यहाँ src/ingestion बाट ingest() बोलाउनुहोस्


def build_reports(**context):
    print("रिपोर्ट बन्दै...")


with DAG(
    dag_id="bfi_returns_daily",
    start_date=datetime(2026, 1, 1),
    schedule="0 6 * * *",
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=10)},
    tags=["nrb", "bfi"],
) as dag:
    ingest = PythonOperator(task_id="ingest", python_callable=run_ingest)
    dbt_run = BashOperator(task_id="dbt_run", bash_command="echo 'dbt run --select silver gold'")
    dbt_test = BashOperator(task_id="dbt_test", bash_command="echo 'dbt test'")
    report = PythonOperator(task_id="report", python_callable=build_reports)

    ingest >> dbt_run >> dbt_test >> report
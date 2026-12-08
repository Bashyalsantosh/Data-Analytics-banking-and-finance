export AIRFLOW_HOME=$(pwd)/airflow_home
export AIRFLOW__CORE__DAGS_FOLDER=$(pwd)/airflow/dags
export AIRFLOW__CORE__LOAD_EXAMPLES=False

airflow db migrate

# DAG मा त्रुटि छ कि छैन जाँच
airflow dags list
airflow dags list-import-errors

# एउटा task मात्र परीक्षण
airflow tasks test bfi_returns_daily ingest 2026-01-01

# Web UI + scheduler (विकासका लागि)
airflow standalone
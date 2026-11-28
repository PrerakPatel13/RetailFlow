FROM apache/airflow:3.4.0
USER root

RUN apt-get update && apt-get install -y gcc && apt-get clean

USER airflow

ENV UV_HTTP_TIMEOUT=60 \
    UV_CONCURRENT_DOWNLOADS=2 \
    UV_DEFAULT_INDEX="https://mirrors.aliyun.com/pypi/simple/"

RUN uv pip install --target /home/airflow/.local/lib/python3.13/site-packages --no-cache databricks-sdk

RUN uv venv /home/airflow/dbt_venv && \
    uv pip install --python /home/airflow/dbt_venv/bin/python --no-cache "dbt-core<1.12" "dbt-databricks<1.13"

ENV PATH="/home/airflow/dbt_venv/bin:${PATH}"
# RetailFlow

An end-to-end retail data engineering pipeline built on a simulated Walmart dataset, following the **Medallion Architecture** (Bronze → Silver → Gold).

## What It Does
* **Bronze (Ingestion):** Incrementally ingests 6 transactional PostgreSQL tables (`customers`, `stores`, `products`, `employees`, `orders`, `order_items`) from Supabase into Databricks Delta tables using cursor-based upserts to prevent duplicates.
* **Silver (Transformation & Quality):** Uses **dbt** to clean and test data in a technical layer (`silver_t`), then dynamically builds a 57-column **One Big Table (OBT)** in `silver_b` using metadata-driven Jinja templating.
* **Gold (Dimensional Modeling):** Builds a **Star Schema** (`fact_orders` and 5 dimensions) using dbt ephemeral models and **dbt Snapshots** to track historical changes automatically via **SCD Type 2**.
* **Orchestration:** Runs the entire workflow on a schedule in a custom Dockerized **Apache Airflow** setup, using the Databricks Python SDK to trigger and poll ingestion jobs before running layer-by-layer dbt models and tests.

## Tech Stack
* **Source:** PostgreSQL (Supabase)
* **Lakehouse & Compute:** Databricks, Delta Lake, Unity Catalog, Spark SQL
* **Transformation & Modeling:** dbt Core, `dbt-databricks`, Jinja2, SQL
* **Orchestration:** Apache Airflow 3.2, Databricks Python SDK
* **Infrastructure & Tooling:** Docker, Docker Compose, Python, `uv`, Git

from airflow.sdk import dag, task
from airflow.providers.standard.operators.bash import BashOperator
import time
from databricks.sdk import WorkspaceClient
from databricks.sdk.service.jobs import RunLifeCycleState, RunResultState


@dag
def orchestrate():

    @task
    def ingest_cdc():
        ws = WorkspaceClient(
        host = "your host name",
        token = "your token"   
        )

        job_trigger = ws.jobs.run_now(job_id=808882913534557)

        while True:

            job_run = ws.jobs.get_run(job_trigger.run_id)

            if job_run.state.life_cycle_state in [RunLifeCycleState.TERMINATED, RunLifeCycleState.SKIPPED, RunLifeCycleState.INTERNAL_ERROR]:
                if job_run.state.result_state == RunResultState.SUCCESS:
                    print("Job completed successfully!")
                    break 
                else:
                    raise Exception(f"Job failed with state: {job_run.state.result_state}")
                    
            time.sleep(5)  # Wait for 5 seconds before checking the job status again
        
        return "CDC Ingestion Completed"
    @task.bash
    def clean_target():
        return "rm -rf /opt/airflow/walmart_project/target /opt/airflow/walmart_project/logs"

    @task.bash
    def source_freshness():
        return "cd /opt/airflow/walmart_project && dbt source freshness"

    silver_technical = BashOperator(
        task_id="silver_technical",
        bash_command="dbt run --select silver_t",
        cwd="/opt/airflow/walmart_project",
    )

    silver_technical_tests = BashOperator(
        task_id="silver_technical_tests",
        bash_command="dbt test --select silver_t",
        cwd="/opt/airflow/walmart_project",
    )

    silver_business = BashOperator(
        task_id="silver_business",
        bash_command="dbt run --select silver_b",
        cwd="/opt/airflow/walmart_project",
    )

    silver_business_tests = BashOperator(
        task_id="silver_business_tests",
        bash_command="dbt test --select silver_b",
        cwd="/opt/airflow/walmart_project",
    )

    gold_ephemeral = BashOperator(
        task_id="gold_ephemeral",
        bash_command="dbt run --select gold.ephemeral",
        cwd="/opt/airflow/walmart_project",
    )

    gold_dimensions = BashOperator(
        task_id="gold_dimensions",
        bash_command="dbt snapshot",
        cwd="/opt/airflow/walmart_project",
    )

    gold_facts = BashOperator(
        task_id="gold_facts",
        bash_command="dbt run --select gold.fact",
        cwd="/opt/airflow/walmart_project",
    )

    (
        ingest_cdc()
        >> clean_target()
        >> source_freshness()
        >> silver_technical
        >> silver_technical_tests
        >> silver_business
        >> silver_business_tests
        >> gold_ephemeral
        >> gold_dimensions
        >> gold_facts
    )


orchestrate_dag = orchestrate()
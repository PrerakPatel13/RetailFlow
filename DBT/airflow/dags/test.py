from databricks.sdk import WorkspaceClient
ws = WorkspaceClient(
    host = "your host name",
    token = "your token"   
)
job_trigger = ws.jobs.run_now(job_id = 808882913534557)
print(job_trigger)
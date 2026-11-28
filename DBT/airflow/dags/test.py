from databricks.sdk import WorkspaceClient
ws = WorkspaceClient(
    host = "your host name",
    token = "your token"   
)
job_trigger = ws.jobs.run_now(job_id = 'your job id')
print(job_trigger)
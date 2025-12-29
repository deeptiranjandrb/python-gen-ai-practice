from dotenv import load_dotenv
load_dotenv()
from fastapi import FastAPI, Query
from .client.rq_client import queue
from .queues.worker import process_query


app = FastAPI()

@app.get("/")
def read_root():
    return {"status": "Server is up and running"}

@app.post("/chat")
def chat(query: str = Query(...,description="the query from user")):
    job = queue.enqueue(process_query, query)
    return {"job_id": job.id, "status": "processing your query"}
@app.get("/job_status")
def get_result(job_id: str = Query(..., description="The job ID to fetch result for")):
    job = queue.fetch_job(job_id)
    if job is None:
        return {"error": "Job not found"}
    if job.is_finished:
        return {"result": job.return_value()}
    else:
        return {"status": "Job is still processing"}
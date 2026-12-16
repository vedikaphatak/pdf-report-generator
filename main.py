
from fastapi import FastAPI, BackgroundTasks
from pathlib import Path
from uuid import uuid4
import subprocess
import sys

app = FastAPI()

BASE_DIR = Path(__file__).resolve().parent
JOBS = {}

@app.get("/health")
def health():
    return {"status": "ok"}

def create_pdf(job_id):
    JOBS[job_id]["status"] = "running"

    try:
        subprocess.run(
            [sys.executable, "scripts/generate_report.py"],
            cwd=BASE_DIR,
            check=True
        )

        JOBS[job_id]["status"] = "completed"
        JOBS[job_id]["file"] = "/reports/download"

    except Exception as error:
        JOBS[job_id]["status"] = "failed"
        JOBS[job_id]["error"] = str(error)

@app.post("/reports/generate")
def generate_report(background_tasks: BackgroundTasks):

    job_id = str(uuid4())

    JOBS[job_id] = {
        "status": "queued"
    }

    background_tasks.add_task(create_pdf, job_id)

    return {
        "message": "Report generation started",
        "job_id": job_id,
        "status": "queued"
    }

@app.get("/jobs/{job_id}")
def check_job(job_id: str):

    if job_id not in JOBS:
        return {"error": "Job not found"}

    return JOBS[job_id]
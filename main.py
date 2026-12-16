
from fastapi import FastAPI, BackgroundTasks, HTTPException
from fastapi.responses import FileResponse
from pathlib import Path
from uuid import uuid4
import subprocess
import sys
import shutil

app = FastAPI()

BASE_DIR = Path(__file__).resolve().parent
REPORTS_DIR = BASE_DIR / "reports"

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

        original_pdf = REPORTS_DIR / "sales_report.pdf"
        saved_pdf = REPORTS_DIR / f"{job_id}.pdf"

        shutil.copy2(original_pdf, saved_pdf)

        JOBS[job_id]["status"] = "completed"
        JOBS[job_id]["file_url"] = f"/reports/{job_id}/file"

    except Exception as error:
        JOBS[job_id]["status"] = "failed"
        JOBS[job_id]["error"] = str(error)


@app.post("/reports/generate")
def generate_report(background_tasks: BackgroundTasks):

    job_id = str(uuid4())

    JOBS[job_id] = {"status": "queued"}

    background_tasks.add_task(create_pdf, job_id)

    return {
        "job_id": job_id,
        "status": "queued"
    }


@app.get("/jobs/{job_id}")
def check_job(job_id: str):

    if job_id not in JOBS:
        raise HTTPException(status_code=404, detail="Job not found")

    return JOBS[job_id]


@app.get("/reports/{job_id}/file")
def download_report(job_id: str):

    if job_id not in JOBS:
        raise HTTPException(status_code=404, detail="Job not found")

    if JOBS[job_id]["status"] != "completed":
        raise HTTPException(status_code=409, detail="Report is not ready")

    pdf_path = REPORTS_DIR / f"{job_id}.pdf"

    if not pdf_path.exists():
        raise HTTPException(status_code=404, detail="PDF file not found")

    return FileResponse(
        path=pdf_path,
        media_type="application/pdf",
        filename="sales_report.pdf"
    )

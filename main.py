
import logging
import subprocess
import sys
import shutil

from pathlib import Path
from uuid import uuid4

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse

import inngest
import inngest.fast_api

app = FastAPI()

BASE_DIR = Path(__file__).resolve().parent
REPORTS_DIR = BASE_DIR / "reports"

JOBS = {}

inngest_client = inngest.Inngest(
    app_id="report-api",
    logger=logging.getLogger("uvicorn"),
)

@app.get("/health")
def health():
    return {"status": "ok"}

def create_pdf(job_id):
    
    saved_pdf = REPORTS_DIR / f"{job_id}.pdf"

    # Idempotency: don't generate the same report twice
    if saved_pdf.exists():
        return str(saved_pdf)

    subprocess.run(
        [sys.executable, "scripts/generate_report.py"],
        cwd=BASE_DIR,
        check=True
    )

    original_pdf = REPORTS_DIR / "sales_report.pdf"

    if not original_pdf.exists():
        raise FileNotFoundError("Generated PDF not found")

    shutil.copy2(original_pdf, saved_pdf)

    return str(saved_pdf)

@inngest_client.create_function(
    fn_id="generate-pdf-report",
    trigger=inngest.TriggerEvent(event="report/generate"),
    retries=2,
)
async def generate_pdf_report(ctx: inngest.Context):

    job_id = ctx.event.data["job_id"]

    JOBS[job_id]["status"] = "running"

    try:
        await ctx.step.run(
            "generate-pdf",
            lambda: create_pdf(job_id)
        )

        JOBS[job_id]["status"] = "done"
        JOBS[job_id]["file_url"] = f"/reports/{job_id}/file"

    except Exception as error:
        JOBS[job_id]["status"] = "failed"
        JOBS[job_id]["error"] = str(error)
        raise

    return {"job_id": job_id, "status": "done"}

@app.post("/reports", status_code=202)
async def generate_report():

    job_id = str(uuid4())

    JOBS[job_id] = {"status": "pending"}

    try:
        await inngest_client.send(
            inngest.Event(
                name="report/generate",
                data={"job_id": job_id},
                id=job_id,
            )
        )
    except Exception as error:
        JOBS[job_id]["status"] = "failed"
        raise HTTPException(
            status_code=503,
            detail=f"Could not queue report: {error}"
        )

    return {
        "job_id": job_id,
        "status": "pending",
        "status_url": f"/reports/{job_id}",
    }

@app.get("/reports/{job_id}")
def check_report(job_id: str):

    if job_id not in JOBS:
        raise HTTPException(status_code=404, detail="Job not found")

    return {
        "job_id": job_id,
        **JOBS[job_id]
    }

@app.get("/reports/{job_id}/file")
def download_report(job_id: str):

    if job_id not in JOBS:
        raise HTTPException(status_code=404, detail="Job not found")

    if JOBS[job_id]["status"] != "done":
        raise HTTPException(
            status_code=409,
            detail="Report is not ready"
        )

    pdf_path = REPORTS_DIR / f"{job_id}.pdf"

    if not pdf_path.exists():
        raise HTTPException(status_code=404, detail="PDF not found")

    return FileResponse(
        path=pdf_path,
        media_type="application/pdf",
        filename="sales_report.pdf"
    )

inngest.fast_api.serve(
    app,
    inngest_client,
    [generate_pdf_report],
)
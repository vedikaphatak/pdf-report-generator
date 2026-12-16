
from fastapi import FastAPI
from fastapi.responses import FileResponse
from pathlib import Path
import subprocess
import sys

app = FastAPI()

BASE_DIR = Path(__file__).resolve().parent
PDF_PATH = BASE_DIR / "reports" / "sales_report.pdf"

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/reports/generate")
def generate_report():

    subprocess.run(
        [sys.executable, "scripts/generate_report.py"],
        cwd=BASE_DIR,
        check=True
    )

    return FileResponse(
        path=PDF_PATH,
        media_type="application/pdf",
        filename="sales_report.pdf"
    )
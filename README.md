# Background PDF Report Generator

A Python-based background job processing system built using **FastAPI** and **Inngest**. It accepts report-generation requests, processes them asynchronously, tracks job status, and provides a downloadable PDF report.

## Features

- Asynchronous PDF report generation
- Fast API response using HTTP 202 Accepted
- Background job execution with Inngest
- Job status tracking
- PDF report download endpoint
- Configured retry attempts for failed executions
- Named Inngest steps for retry-safe execution
- SQLite database for report data

## Tech Stack

- Python
- FastAPI
- Inngest
- SQLite
- Uvicorn
- PowerShell

## Project Structure

```text
pdf-report-generator/
│
├── main.py
├── requirements.txt
├── README.md
├── report.db
│
├── reports/
│   └── Generated PDF reports
│
└── scripts/
    └── generate_report.py
```

## Installation

Clone the repository:

```bash
git clone https://github.com/vedikaphatak/pdf-report-generator.git
cd pdf-report-generator
```

Create a virtual environment:

```powershell
python -m venv .venv
```

Activate it:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
pip install -r requirements.txt
```

## Run the Application

### Terminal 1 — Start FastAPI

```powershell
$env:INNGEST_DEV="1"
python -m uvicorn main:app --reload
```

### Terminal 2 — Start Inngest Dev Server

```powershell
npx inngest-cli@latest dev -u http://localhost:8000/api/inngest
```

Open the Inngest dashboard:

http://localhost:8288

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Check API health |
| POST | `/reports` | Submit a report-generation job |
| GET | `/reports/{job_id}` | Check job status |
| GET | `/reports/{job_id}/file` | Download generated PDF |

## Job Processing Workflow

1. Client sends a POST request to `/reports`.
2. FastAPI creates a unique job ID.
3. FastAPI sends a `report/generate` event to Inngest.
4. API immediately responds with HTTP 202 Accepted.
5. Inngest executes the background function.
6. The report-generation script creates a PDF.
7. Job status is updated.
8. Client checks the status endpoint.
9. Once completed, the PDF can be downloaded.

## Retry Configuration

The background function is configured with two retries:

```python
retries=2
```

Inngest retries failed function executions according to this configuration.

## Testing

Submit a report-generation request:

```powershell
Invoke-WebRequest -Method POST -Uri "http://127.0.0.1:8000/reports" -UseBasicParsing
```

Check the job status:

```powershell
Invoke-RestMethod "http://127.0.0.1:8000/reports/YOUR_JOB_ID"
```

Download the PDF:

```powershell
Invoke-WebRequest "http://127.0.0.1:8000/reports/YOUR_JOB_ID/file" -OutFile ".\reports\test-report.pdf" -UseBasicParsing
```

## Current Implementation Notes

- Job status is currently stored in an in-memory dictionary.
- The report data is stored in SQLite.
- The Inngest function has retry configuration.
- The PDF generation uses a named Inngest step.
- Persistent job-status storage and external failure notifications are future improvements unless separately implemented and tested.

## Author

Vedika Phatak

GitHub: https://github.com/vedikaphatak
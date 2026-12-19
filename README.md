# Background PDF Report Generator

A Python-based background job processing system that generates downloadable PDF sales reports on demand. It uses FastAPI to accept requests, Inngest to process jobs asynchronously, SQLite to store sales data, and Playwright with Chromium to render reports as PDFs.

## What It Does

A client submits a report-generation request. The API immediately responds with HTTP `202 Accepted` and a unique job ID. Inngest processes the job in the background. The client can check the job status and download the PDF after generation is complete.

**Intended users:** Developers or small business teams who need to generate sales-summary reports without keeping an API request open while the PDF is being created.

## Features

- Asynchronous report-generation requests
- HTTP `202 Accepted` response
- Background processing using Inngest
- Unique job IDs
- Job status endpoint
- PDF download endpoint
- Two configured Inngest retries
- Named Inngest step for PDF generation
- SQLite queries for sales summaries
- PDF rendering using Playwright and Chromium

## Technology Stack

- Python
- FastAPI
- Inngest
- SQLite
- Playwright
- Chromium
- Uvicorn
- PowerShell (Windows setup examples)

## Project Structure

```text
pdf-report-generator/
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
├── report.db
├── scripts/
│   └── generate_report.py
└── reports/
    └── Generated PDF files (created at runtime)
```

The `reports/` directory is generated locally and is excluded from Git. The SQLite database `report.db` is included so a fresh clone has the sample sales data required by the report-generation script.

## Requirements

- Python 3.11 or later
- Node.js and npm (for the Inngest development CLI)
- Git
- Internet connection for installing dependencies and the Inngest CLI

## Installation on Windows

Clone the repository:

```powershell
git clone https://github.com/vedikaphatak/pdf-report-generator.git
cd pdf-report-generator
```

Create and activate a virtual environment:

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, run the commands using the virtual-environment Python directly:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Install Python dependencies:

```powershell
python -m pip install -r requirements.txt
```

Install the Chromium browser used by Playwright:

```powershell
python -m playwright install chromium
```

If `python` is not recognized, use:

```powershell
.\.venv\Scripts\python.exe -m playwright install chromium
```

## Run the Application

Open two PowerShell terminals in the project directory.

**Terminal 1 — Start FastAPI:**

```powershell
$env:INNGEST_DEV="1"
.\.venv\Scripts\python.exe -m uvicorn main:app --reload
```

**Terminal 2 — Start the Inngest development server:**

```powershell
npx inngest-cli@latest dev -u http://localhost:8000/api/inngest
```

Open the local Inngest dashboard at:

```text
http://localhost:8288
```

FastAPI runs at:

```text
http://127.0.0.1:8000
```

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | Check API health |
| POST | `/reports` | Queue a new report-generation job |
| GET | `/reports/{job_id}` | Check job status |
| GET | `/reports/{job_id}/file` | Download the generated PDF |

### Example: Create a report

```powershell
$response = Invoke-RestMethod -Method POST -Uri "http://127.0.0.1:8000/reports"
$id = $response.job_id
$response
```

The API responds with a job ID and a `pending` status.

### Example: Check job status

```powershell
Invoke-RestMethod "http://127.0.0.1:8000/reports/$id"
```

Possible statuses include `pending`, `running`, `done`, and `failed`.

### Example: Wait for completion

```powershell
do {
    $status = Invoke-RestMethod "http://127.0.0.1:8000/reports/$id"
    Write-Host "Current Status:" $status.status

    if ($status.status -eq "pending" -or $status.status -eq "running") {
        Start-Sleep -Seconds 3
    }
} while ($status.status -eq "pending" -or $status.status -eq "running")
```

### Example: Download the PDF

```powershell
Invoke-WebRequest "http://127.0.0.1:8000/reports/$id/file" -OutFile ".\reports\demo-report.pdf" -UseBasicParsing
```

The downloaded PDF is saved as `reports/demo-report.pdf`.

## Architecture and Workflow

```mermaid
flowchart TD
    A[Client] --> B[FastAPI POST /reports]
    B --> C[Create unique job ID]
    C --> D[Send report/generate event]
    D --> E[Inngest background function]
    E --> F[Named generate-pdf step]
    F --> G[generate_report.py]
    G --> H[SQLite report.db]
    G --> I[HTML sales report]
    I --> J[Playwright and Chromium]
    J --> K[PDF file]
    K --> L[reports/job_id.pdf]
    A --> M[GET job status]
    M --> N[GET PDF download]
```

## Report Contents

The generated sales report includes:

- Total number of orders
- Total revenue
- Average order value
- Revenue grouped by product
- Revenue grouped by the stored `created_at` value
- Report-generation date

The report data is queried from the SQLite `orders` table.

## Implementation Decisions

- **Asynchronous processing:** The API queues a background event rather than waiting for PDF generation to finish.
- **Named Inngest step:** PDF generation is wrapped in a named step to support Inngest's step execution and retry behavior.
- **Job-specific PDF files:** Each job gets a PDF named with its unique job ID.
- **Idempotency check:** The code checks whether the job-specific PDF already exists before generating it again.

## Testing and Results

The following checks were performed during local development:

| Test | Observed result |
|---|---|
| SQLite database inspection | `orders` table found; 200 records verified |
| Direct PDF generation | PDF generated successfully |
| Generated PDF file | `sales_report.pdf`, 47,495 bytes |
| Create report API | Job request accepted |
| Background job status | Changed from `running` to `done` |
| PDF download endpoint | Downloaded `demo-report.pdf`, 47,495 bytes |

These are local development results. A clean installation on another computer should be tested separately before claiming cross-machine reproducibility.

## Limitations

- Job status is stored in an in-memory Python dictionary. Restarting the FastAPI process loses existing job-status information.
- The report data is read from a local SQLite database.
- The current implementation uses a shared intermediate file named `sales_report.pdf`, so concurrent PDF-generation jobs may need stronger file isolation.
- The application does not currently provide authentication or authorization.
- There is no external notification system for completed or failed jobs.
- The current report groups sales by the stored `created_at` value; it does not normalize timestamps into calendar days.

## Future Improvements

- Persist job status in a database.
- Add authentication and authorization.
- Use job-specific temporary output paths for safer concurrent execution.
- Add external notifications for completed and failed jobs.
- Add automated tests for API endpoints and report generation.
- Add configurable report filters and date ranges.

## AI Assistance Disclosure

ChatGPT was used as a learning, debugging, and documentation assistant during development. I reviewed the implementation, ran the application locally, and checked the generated PDF and background-job workflow.

## Author

**Vedika Phatak**

GitHub: https://github.com/vedikaphatak

Project repository: https://github.com/vedikaphatak/pdf-report-generator
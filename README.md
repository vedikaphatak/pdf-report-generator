# PDF Report Generator

A Python-based reporting application that retrieves order data from SQLite, performs SQL aggregations, generates PDF sales reports, and provides API-based background report generation using FastAPI.

## Features

- SQLite database with 200 sample shop orders.
- SQL-based sales calculations.
- Total orders, total revenue and average order value.
- Product-wise and daily revenue reports.
- PDF generation using Playwright and Chromium.
- FastAPI endpoints for generating reports and checking job status.
- Background PDF generation.
- Unique PDF files for generated jobs.
- PDF download endpoint.

## Tech Stack

- Python
- FastAPI
- SQLite
- SQL
- Playwright
- Chromium
- Git and GitHub

## Project Structure

```text
pdf-report-generator/
│
├── scripts/
│   ├── seed.py
│   ├── report_data.py
│   └── generate_report.py
│
├── reports/
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Setup and Installation

### 1. Clone the repository

```bash
git clone https://github.com/vedikaphatak/pdf-report-generator.git
cd pdf-report-generator
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment on Windows

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Install Chromium

```bash
python -m playwright install chromium
```

### 6. Generate sample data

```bash
python scripts/seed.py
```

### 7. Start the FastAPI server

```bash
python -m uvicorn main:app --reload --port 8000
```

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | Check API status |
| POST | `/reports/generate` | Start PDF generation |
| GET | `/jobs/{job_id}` | Check background job status |
| GET | `/reports/{job_id}/file` | Download generated PDF |

Interactive API documentation:

`http://localhost:8000/docs`

## Report Contents

The generated PDF includes:

- Total number of orders
- Total sales revenue
- Average order value
- Product-wise revenue
- Daily revenue

## Current Limitations

- Background job status is stored in memory and is lost when the server restarts.
- The application currently uses a local SQLite database.
- Scheduled report generation is not implemented.

## Author

**Vedika Phatak**

GitHub: https://github.com/vedikaphatak

Project Repository: https://github.com/vedikaphatak/pdf-report-generator

\# Background PDF Report Generator — Build Write-up



\## What I built



I built a background PDF report-generation application using Python, FastAPI, Inngest, SQLite and Playwright. It accepts report requests through an API, creates a unique job ID, processes the report asynchronously and provides an endpoint to download the completed PDF.



\## Why I chose this stack



I used FastAPI because it provides a straightforward way to create API endpoints in Python. Inngest handles background execution and retries, while SQLite stores the sales data used by the report. Playwright with Chromium converts the HTML report into a PDF.



\## The hardest problem



One challenging part was getting the API and Inngest development server connected correctly. I had to inspect the local Inngest endpoint, check the server responses and follow the job status until the background function completed. This taught me to debug the complete workflow rather than focusing on only one file.



\## What works



The application successfully accepted a report request, processed a background job until it reached `done`, and downloaded a generated PDF during local testing.



\## Current limitation



Job status is held in an in-memory dictionary. A FastAPI restart loses previous job-status information. The shared intermediate PDF filename also needs safer handling for concurrent jobs.



\## What I will build next



I plan to move job-status storage into a persistent database, use job-specific temporary output files and add automated tests for the API and background workflow.


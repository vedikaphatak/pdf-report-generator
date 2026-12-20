\# A Letter to My Week 1 Self



Dear Week 1 Me,



When I started this internship, I wanted to understand how backend systems work in practical projects and how AI-related tools can be integrated into real applications.



At the beginning, concepts like APIs, databases, background jobs, and deployment workflows felt disconnected. Building the Background PDF Report Generator helped me understand how these pieces work together.



\## What I built



I developed a background PDF report generation system using Python, FastAPI, Inngest, SQLite, and Playwright.



The application accepts a report-generation request through an API, creates a unique job ID, and processes the PDF generation in the background. The user can check the job status and download the generated report once it is complete.



\## What challenged me



One of the biggest challenges was understanding how the FastAPI application communicates with Inngest during local development.



I also had to debug command-line issues, file paths, database access, and the PDF generation process. Testing each endpoint separately helped me identify problems instead of changing several things at once.



\## What I learned



1\. Build and test one small part at a time.

2\. Understand what a tool or library does instead of blindly copying code.

3\. Use logs, API responses, and file checks to debug problems.

4\. Document limitations honestly instead of claiming that an application is production-ready.



\## What I would improve next



The current implementation stores job status in memory, so restarting the API can lose status information. I would replace this with persistent database storage.



I would also improve temporary-file handling to make concurrent report generation safer and add automated tests for the API and background workflow.



\## My experience with AI assistance



I used AI assistance to understand concepts, troubleshoot errors, and improve documentation. I reviewed the implementation and tested the application locally.



The most important lesson was that AI suggestions are useful only when I understand, verify, and test the result.



\## Final reflection



This project helped me move beyond writing individual API endpoints and understand a complete backend workflow involving databases, background processing, and generated files.



I want to continue building practical backend and AI-powered applications, focusing on reliability, testing, and real-world problem solving.


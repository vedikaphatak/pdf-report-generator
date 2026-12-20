\# FlyRank AI Internship — Final Submission Index



\*\*Name:\*\* Vedika Phatak  

\*\*Track:\*\* Backend AI Engineering  

\*\*GitHub:\*\* https://github.com/vedikaphatak



\## 1. Project and Track Deliverables



| Deliverable | Description | Link |

|---|---|---|

| FL-04 | Source-Grounded Study Notes | https://general-ai-fluency.netlify.app/study-4d |

| FL-06 | Source-Grounded Study Coach | \[Add verified project link] |

| A8 | Background PDF Report Generator | https://github.com/vedikaphatak/pdf-report-generator |

| FL-09 | README and project documentation | https://github.com/vedikaphatak/pdf-report-generator |

| FL-09 | Demo video | \[Add video link after recording] |



\## 2. Capstone Portfolio



\*\*Live portfolio:\*\* https://vedikaphatak.netlify.app/



\*\*Custom domain:\*\* \[Add domain if configured]



\*\*FlyRank graduate badge:\*\* \[Add verification badge/page link after installation]



\## 3. Build Write-up



The Background PDF Report Generator uses Python, FastAPI, Inngest, SQLite and Playwright.



The API accepts report requests and returns HTTP 202 Accepted. Inngest handles background processing, while the report-generation script queries sales data from SQLite and renders a PDF using Playwright.



A key design decision was to use asynchronous processing so the API does not need to wait for PDF generation. One current limitation is that job status is stored in an in-memory dictionary and is lost when the API process restarts.



\## 4. Build-in-Public Story



\[Add published post link]



\## 5. Retrospective



See `RETROSPECTIVE.md`.



\## 6. Next Build Plan



\*\*Next piece:\*\* Add persistent job-status storage to the Background PDF Report Generator.



\*\*Plan:\*\* Replace the in-memory job dictionary with database-backed job records, then test status retrieval after restarting the API.



\*\*Reminder:\*\* Add this as the next development task after completing the internship submission.



\## 7. Final Review



\- \[ ] Hours log completed using actual hours.

\- \[ ] Portfolio and public links checked.

\- \[ ] Demo video recorded and shared.

\- \[ ] Build-in-public post published.

\- \[ ] Graduate badge installed and linked to verification page.

\- \[ ] Portfolio submitted to the FlyRank showcase.

\- \[ ] Final review checkpoint submitted.

\- \[ ] Reviewer sign-off received.


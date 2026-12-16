
from fastapi import FastAPI

# Create our FastAPI application
app = FastAPI()

# Create a health-check endpoint
@app.get("/health")
def health_check():
    return {"status": "ok"}
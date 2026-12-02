
from fastapi import FastAPI

app = FastAPI(
    title="AI Learning & Student Performance System",
    description="AI-powered education and student analytics platform",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "Welcome to AI Learning System",
        "status": "Running"
    }

@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }

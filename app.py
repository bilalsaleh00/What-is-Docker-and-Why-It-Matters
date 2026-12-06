
from fastapi import FastAPI

app = FastAPI(title="My First Docker API")


@app.get("/")
def home():
    return {
        "message": "Hello from FastAPI inside Docker!"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }

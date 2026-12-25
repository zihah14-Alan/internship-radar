from fastapi import FastAPI
from app.loader import load_postings

app = FastAPI()

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/jobs")
def jobs():
    return load_postings()
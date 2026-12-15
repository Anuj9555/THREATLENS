from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from backend.scanner import analyze_code

app = FastAPI(
    title="AI Code Security Analyzer",
    version="1.0.0",
    description="Static-analysis MVP for detecting common source-code security issues."
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class CodeRequest(BaseModel):
    filename: str = "uploaded_code.txt"
    code: str


@app.get("/")
def root():
    return {
        "project": "AI Code Security Analyzer",
        "status": "running",
        "docs": "/docs"
    }


@app.post("/api/analyze")
def analyze(request: CodeRequest):
    if not request.code.strip():
        raise HTTPException(status_code=400, detail="Code cannot be empty.")

    return analyze_code(request.filename, request.code)

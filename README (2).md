# AI Code Security Analyzer

AI-powered source-code security analysis platform combining static analysis, machine learning, and Generative AI.

## Features
- Upload/paste source code
- Rule-based detection for SQL injection, XSS, hardcoded secrets and command injection
- Security score and severity levels
- Explainable findings with affected line numbers
- REST API using FastAPI
- Simple React-ready backend structure
- Dataset/training pipeline placeholder for ML expansion

## Current MVP
The first version is intentionally deterministic and easy to run. It provides a reliable baseline before adding a trained ML model.

## Run locally

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# Linux/macOS
source .venv/bin/activate

pip install -r requirements.txt
uvicorn backend.main:app --reload
```

Open http://127.0.0.1:8000/docs

## API
POST `/api/analyze`

Example JSON:
```json
{
  "filename": "example.py",
  "code": "password = \"admin123\""
}
```

## Project roadmap
1. Rule-based security scanner
2. AST/Tree-sitter parsing
3. ML vulnerability classifier
4. CodeBERT/GraphCodeBERT experiments
5. OWASP RAG knowledge base
6. AI remediation suggestions
7. GitHub repository scanning
8. CI/CD integration
9. React security dashboard

# API

## GET /

Returns service status.

## POST /api/analyze

Request:

```json
{
  "filename": "app.py",
  "code": "password = \"admin123\""
}
```

Response contains:
- security_score
- risk_level
- finding counts
- vulnerability findings
- affected line
- explanation
- recommendation

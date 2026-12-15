import re
from typing import List, Dict


SEVERITY_SCORE = {
    "CRITICAL": 10,
    "HIGH": 8,
    "MEDIUM": 5,
    "LOW": 2,
}


RULES = [
    {
        "id": "SEC001",
        "name": "Hardcoded Secret",
        "severity": "HIGH",
        "category": "Secrets",
        "pattern": re.compile(
            r"(?i)\b(api[_-]?key|secret[_-]?key|password|passwd|token)\s*=\s*['\"][^'\"]+['\"]"
        ),
        "description": "A credential-like value appears to be hardcoded in source code.",
        "recommendation": "Move secrets to environment variables or a secure secrets manager."
    },
    {
        "id": "SEC002",
        "name": "Potential SQL Injection",
        "severity": "HIGH",
        "category": "Injection",
        "pattern": re.compile(
            r"(?i)(select|insert|update|delete).*(\+|%s|format\(|f['\"]|\.format\()"
        ),
        "description": "SQL text appears to be constructed using dynamic input.",
        "recommendation": "Use parameterized queries/prepared statements and validate input."
    },
    {
        "id": "SEC003",
        "name": "Potential Command Injection",
        "severity": "CRITICAL",
        "category": "Injection",
        "pattern": re.compile(
            r"(?i)\b(os\.system|subprocess\.call|subprocess\.run|popen)\s*\("
        ),
        "description": "A system-command execution API was detected. If its argument contains untrusted input, command injection may be possible.",
        "recommendation": "Avoid shell execution where possible, pass arguments as an array, and strictly validate untrusted input."
    },
    {
        "id": "SEC004",
        "name": "Potential XSS",
        "severity": "MEDIUM",
        "category": "Cross-Site Scripting",
        "pattern": re.compile(
            r"(?i)(innerHTML|outerHTML|document\.write\s*\()"
        ),
        "description": "A DOM sink commonly associated with unsafe HTML injection was detected.",
        "recommendation": "Prefer safe DOM APIs such as textContent and sanitize untrusted HTML before rendering."
    },
    {
        "id": "SEC005",
        "name": "Weak Cryptographic Hash",
        "severity": "MEDIUM",
        "category": "Cryptography",
        "pattern": re.compile(
            r"(?i)\b(md5|sha1)\s*\("
        ),
        "description": "A weak cryptographic hash function was detected.",
        "recommendation": "Use modern cryptographic algorithms such as SHA-256 where hashing is appropriate; use password-specific password hashing such as Argon2 or bcrypt for passwords."
    },
]


def scan_lines(code: str) -> List[Dict]:
    findings = []
    for line_number, line in enumerate(code.splitlines(), start=1):
        for rule in RULES:
            if rule["pattern"].search(line):
                findings.append({
                    "rule_id": rule["id"],
                    "title": rule["name"],
                    "category": rule["category"],
                    "severity": rule["severity"],
                    "line": line_number,
                    "code": line.strip(),
                    "description": rule["description"],
                    "recommendation": rule["recommendation"],
                })
    return findings


def calculate_score(findings: List[Dict]) -> int:
    deduction = sum(SEVERITY_SCORE[f["severity"]] for f in findings)
    return max(0, 100 - deduction)


def analyze_code(filename: str, code: str) -> Dict:
    findings = scan_lines(code)
    score = calculate_score(findings)

    counts = {"CRITICAL": 0, "HIGH": 0, "MEDIUM": 0, "LOW": 0}
    for finding in findings:
        counts[finding["severity"]] += 1

    return {
        "filename": filename,
        "security_score": score,
        "risk_level": (
            "CRITICAL" if counts["CRITICAL"] else
            "HIGH" if counts["HIGH"] else
            "MEDIUM" if counts["MEDIUM"] else
            "LOW" if counts["LOW"] else
            "SECURE"
        ),
        "summary": {
            "total_findings": len(findings),
            "critical": counts["CRITICAL"],
            "high": counts["HIGH"],
            "medium": counts["MEDIUM"],
            "low": counts["LOW"],
        },
        "findings": findings,
    }

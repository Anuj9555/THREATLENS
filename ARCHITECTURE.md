# Architecture

```text
             Source Code / Repository
                       |
                       v
                Code Preprocessor
                       |
          +------------+------------+
          |                         |
          v                         v
   Static Rule Scanner       AST / Parser Layer
          |                         |
          +------------+------------+
                       |
                       v
                ML Classifier
                       |
                       v
               Risk Correlation
                       |
             +---------+---------+
             |                   |
             v                   v
        Security Score      AI Explanation
             |                   |
             +---------+---------+
                       |
                       v
                Web Dashboard
```

## Future architecture

Add:
- Tree-sitter/AST analysis
- Semgrep integration
- real vulnerability dataset
- CodeBERT/GraphCodeBERT
- OWASP/RAG knowledge base
- LLM remediation assistant
- GitHub integration
- CI/CD scanning

# Dataset

Do not commit private source code or secrets.

For the ML phase, use a properly licensed public vulnerability dataset. Store the processed training data here and document:
- dataset name/source
- license
- number of samples
- language(s)
- vulnerability classes
- train/validation/test split
- evaluation metrics

Recommended target schema:

```text
code,label,vulnerability_type
...
```

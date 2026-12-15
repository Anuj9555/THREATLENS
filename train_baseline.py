"""Small baseline ML experiment.

This is intentionally separate from the deterministic scanner. Replace the
toy examples with a real labelled vulnerability dataset before claiming
production ML performance.
"""

from pathlib import Path
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression

samples = [
    "password = 'admin123'",
    "api_key = 'secret-value'",
    "query = 'SELECT * FROM users WHERE id=' + user_id",
    "print('hello world')",
    "total = price * quantity",
    "message = input('Enter name: ')",
]

labels = [
    "hardcoded_secret",
    "hardcoded_secret",
    "sql_injection",
    "safe",
    "safe",
    "safe",
]

model = Pipeline([
    ("tfidf", TfidfVectorizer(ngram_range=(1, 2))),
    ("classifier", LogisticRegression(max_iter=1000)),
])

model.fit(samples, labels)

Path("models").mkdir(exist_ok=True)
joblib.dump(model, "models/baseline_vulnerability_classifier.joblib")

print("Saved models/baseline_vulnerability_classifier.joblib")
print("IMPORTANT: this is only a demonstration baseline. Use a real labelled dataset for evaluation.")

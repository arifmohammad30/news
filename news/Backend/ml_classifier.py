import json
from functools import lru_cache
from pathlib import Path

try:
    import joblib
except ImportError:  # pragma: no cover - handled at runtime when dependency missing
    joblib = None


ARTIFACTS_DIR = Path(__file__).resolve().parent / "model_artifacts"
MODEL_PATH = ARTIFACTS_DIR / "fake_news_model.joblib"
VECTORIZER_PATH = ARTIFACTS_DIR / "fake_news_vectorizer.joblib"
METRICS_PATH = ARTIFACTS_DIR / "evaluation_metrics.json"
MODEL_NAME = "TF-IDF + Logistic Regression"


@lru_cache(maxsize=1)
def load_classifier_artifacts():
    if joblib is None:
        return None
    if not MODEL_PATH.exists() or not VECTORIZER_PATH.exists():
        return None

    model = joblib.load(MODEL_PATH)
    vectorizer = joblib.load(VECTORIZER_PATH)

    metrics = None
    if METRICS_PATH.exists():
        with METRICS_PATH.open("r", encoding="utf-8") as metrics_file:
            metrics = json.load(metrics_file)

    return {
        "model": model,
        "vectorizer": vectorizer,
        "metrics": metrics,
    }


def predict_with_classifier(article_text: str):
    artifacts = load_classifier_artifacts()
    if artifacts is None:
        return {
            "status": "unavailable",
            "model_name": MODEL_NAME,
            "message": "Model artifacts not found. Train the classifier first.",
        }

    cleaned_text = (article_text or "").strip()
    if not cleaned_text:
        return {
            "status": "unavailable",
            "model_name": MODEL_NAME,
            "message": "No text available for classifier inference.",
        }

    vector = artifacts["vectorizer"].transform([cleaned_text])
    model = artifacts["model"]
    label = model.predict(vector)[0]

    confidence = None
    probabilities = None
    if hasattr(model, "predict_proba"):
        proba = model.predict_proba(vector)[0]
        confidence = float(max(proba))
        probabilities = {
            class_label: float(score)
            for class_label, score in zip(model.classes_, proba)
        }

    return {
        "status": "available",
        "model_name": MODEL_NAME,
        "label": str(label),
        "confidence": confidence,
        "probabilities": probabilities,
        "evaluation_metrics": artifacts["metrics"],
    }
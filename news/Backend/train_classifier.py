import argparse
import json
from pathlib import Path

import joblib
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix, f1_score, precision_score, recall_score
from sklearn.model_selection import train_test_split


ARTIFACTS_DIR = Path(__file__).resolve().parent / "model_artifacts"
DEFAULT_DATASET_DIRS = [
    Path(__file__).resolve().parent / "datasets",
    Path(__file__).resolve().parent.parent / "datasets",
]


def resolve_dataset_dir(dataset_dir: str | None = None):
    if dataset_dir:
        candidate = Path(dataset_dir)
        if candidate.exists():
            return candidate
        raise FileNotFoundError(f"Dataset directory not found: {candidate}")

    for candidate in DEFAULT_DATASET_DIRS:
        if candidate.exists():
            return candidate

    raise FileNotFoundError(
        "Dataset directory not found. Expected datasets under news/Backend/datasets or news/datasets."
    )


def load_dataset(dataset_dir: Path):
    fake_path = dataset_dir / "Fake.csv"
    true_path = dataset_dir / "True.csv"
    combined_path = dataset_dir / "news_dataset.csv"

    if fake_path.exists() and true_path.exists():
        fake_df = pd.read_csv(fake_path)
        true_df = pd.read_csv(true_path)
        fake_df["label"] = "Fake"
        true_df["label"] = "Real"
        dataset = pd.concat([fake_df, true_df], ignore_index=True)
    elif combined_path.exists():
        dataset = pd.read_csv(combined_path)
    else:
        raise FileNotFoundError(
            "Expected Fake.csv and True.csv, or a combined news_dataset.csv file."
        )

    if "text" not in dataset.columns or "label" not in dataset.columns:
        raise ValueError("Dataset must contain 'text' and 'label' columns.")

    dataset = dataset[["text", "label"]].dropna()
    dataset["text"] = dataset["text"].astype(str)
    dataset["label"] = dataset["label"].astype(str)
    return dataset


def train_baseline_classifier(dataset_dir: str | None = None):
    resolved_dataset_dir = resolve_dataset_dir(dataset_dir)
    dataset = load_dataset(resolved_dataset_dir)

    train_df, test_df = train_test_split(
        dataset,
        test_size=0.2,
        random_state=42,
        stratify=dataset["label"],
    )

    vectorizer = TfidfVectorizer(
        stop_words="english",
        max_features=50000,
        ngram_range=(1, 2),
    )

    x_train = vectorizer.fit_transform(train_df["text"])
    x_test = vectorizer.transform(test_df["text"])

    model = LogisticRegression(max_iter=1000, class_weight="balanced")
    model.fit(x_train, train_df["label"])

    predictions = model.predict(x_test)
    metrics = {
        "dataset": "Fake.csv + True.csv baseline" if (resolved_dataset_dir / "Fake.csv").exists() else "Combined dataset",
        "dataset_dir": str(resolved_dataset_dir),
        "model_name": "TF-IDF + Logistic Regression",
        "test_size": len(test_df),
        "accuracy": float(accuracy_score(test_df["label"], predictions)),
        "precision_weighted": float(precision_score(test_df["label"], predictions, average="weighted", zero_division=0)),
        "recall_weighted": float(recall_score(test_df["label"], predictions, average="weighted", zero_division=0)),
        "f1_weighted": float(f1_score(test_df["label"], predictions, average="weighted", zero_division=0)),
        "confusion_matrix": confusion_matrix(test_df["label"], predictions, labels=["Fake", "Real"]).tolist(),
        "classification_report": classification_report(test_df["label"], predictions, output_dict=True, zero_division=0),
    }

    ARTIFACTS_DIR.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, ARTIFACTS_DIR / "fake_news_model.joblib")
    joblib.dump(vectorizer, ARTIFACTS_DIR / "fake_news_vectorizer.joblib")
    with (ARTIFACTS_DIR / "evaluation_metrics.json").open("w", encoding="utf-8") as metrics_file:
        json.dump(metrics, metrics_file, indent=2)

    return metrics


def main():
    parser = argparse.ArgumentParser(description="Train a baseline fake-news classifier.")
    parser.add_argument("--dataset-dir", required=False, help="Path containing Fake.csv and True.csv.")
    args = parser.parse_args()
    metrics = train_baseline_classifier(args.dataset_dir)
    print(json.dumps(metrics, indent=2))


if __name__ == "__main__":
    main()
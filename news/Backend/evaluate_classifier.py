import json
from pathlib import Path


ARTIFACTS_PATH = Path(__file__).resolve().parent / "model_artifacts" / "evaluation_metrics.json"


def main():
    if not ARTIFACTS_PATH.exists():
        raise FileNotFoundError("No evaluation_metrics.json found. Train the classifier first.")

    with ARTIFACTS_PATH.open("r", encoding="utf-8") as metrics_file:
        metrics = json.load(metrics_file)

    print(json.dumps(metrics, indent=2))


if __name__ == "__main__":
    main()
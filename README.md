# News Veracity Detector

## Overview

News Veracity Detector is a hybrid misinformation analysis system for news articles. It combines a trained fake-news classifier with an AI-assisted verification workflow. The system accepts a news URL or pasted article text, extracts factual claims, evaluates source reliability and framing, checks external fact-check evidence, and produces both a classifier result and a credibility report.

The active application consists of:

- `news/Backend`: FastAPI backend
- `news/Fronted`: React frontend

## Problem Statement

The project addresses the spread of misleading and fake news by helping users evaluate whether an article appears credible. The system combines writing-style cues, source trust, claim extraction, bias analysis, and external fact-check evidence instead of relying on a single heuristic.

## What The System Does

1. Accepts a news article URL or raw article text.
2. Extracts and cleans the article content.
3. Assigns a publisher reliability tier based on known source domains.
4. Uses Together AI to extract verifiable claims and generate a bias report.
5. Queries the Google Fact Check API for matching fact-check records.
6. Searches trusted domains for corroborating evidence.
7. Synthesizes the evidence into claim-level verdicts.
8. Produces a final credibility score with a breakdown by source, evidence, and bias.
9. Runs a trained baseline classifier when model artifacts are available.
10. Displays a combined final decision from the trained model and verification workflow.

## System Output

The frontend displays:

- trained model prediction
- trained model confidence
- saved evaluation metrics when available
- final combined decision
- final credibility score
- score breakdown
- publisher tier
- bias report
- claim-by-claim verification results
- supporting evidence snippets

## Technical Stack

### Backend

- Python
- FastAPI
- Crawl4AI
- Together AI
- Google Fact Check API
- scikit-learn
- pandas

### Frontend

- React
- Vite
- Framer Motion
- Tailwind CSS

## Repository Structure

```text
news/
  Backend/
    api.py
    final_main.py
    ml_classifier.py
    train_classifier.py
    evaluate_classifier.py
    requirements.txt
    .env.example
    start_backend.ps1
  Fronted/
    src/
    package.json
    .env.example
    start_frontend.ps1
```

## Environment Variables

### Backend

Create `news/Backend/.env` from `news/Backend/.env.example` and set:

```env
TOGETHER_AI_API_KEY=your_together_key
GOOGLE_API_KEY=your_google_fact_check_key
```

### Frontend

Create `news/Fronted/.env` from `news/Fronted/.env.example` and set:

```env
VITE_API_BASE_URL=http://localhost:8000
```

## How To Run

### Backend

From `news/Backend`:

```powershell
Copy-Item .env.example .env
powershell -ExecutionPolicy Bypass -File .\start_backend.ps1
```

From the repository root:

```powershell
powershell -ExecutionPolicy Bypass -File .\start_backend.ps1
```

If Crawl4AI requires a browser download:

```powershell
powershell -ExecutionPolicy Bypass -File .\start_backend.ps1 -InstallBrowser
```

The backend startup script creates its virtual environment under `%LOCALAPPDATA%\news-veracity-detector\backend-venv` by default to avoid Windows long-path failures when installing `crawl4ai` dependencies.

Backend runs at `http://localhost:8000`.

API documentation is available at `http://localhost:8000/docs`.

## Train The Baseline Classifier

Recommended dataset for a fast project timeline:

- Kaggle Fake and Real News Dataset with `Fake.csv` and `True.csv`

Why this is the best option right now:

- already binary labeled
- easy to train quickly
- widely used for baseline fake-news classification
- works well with TF-IDF plus Logistic Regression

Place `Fake.csv` and `True.csv` in a local folder, then from `news/Backend` run:

```powershell
.\.venv\Scripts\python.exe .\train_classifier.py --dataset-dir C:\path\to\dataset-folder
```

This saves model artifacts to `news/Backend/model_artifacts` and generates:

- `fake_news_model.joblib`
- `fake_news_vectorizer.joblib`
- `evaluation_metrics.json`

To print the saved metrics later:

```powershell
.\.venv\Scripts\python.exe .\evaluate_classifier.py
```

### Frontend

From `news/Fronted`:

```powershell
Copy-Item .env.example .env
powershell -ExecutionPolicy Bypass -File .\start_frontend.ps1
```

From the repository root:

```powershell
powershell -ExecutionPolicy Bypass -File .\start_frontend.ps1
```

Frontend runs at `http://localhost:5173`.

## API Summary

- `POST /analyze`: starts an analysis task
- `GET /results/{request_id}`: returns processing status or the final report

## Alignment With The Required Deliverables

### 1. Develop an AI model to analyze news articles and classify them as fake or real

Status: Partially satisfied

The current system now supports a trained baseline classifier and a verification workflow. The trained classifier can output a strict binary `Fake` or `Real` label after artifacts are generated. The verification workflow also outputs a separate rule-based verdict and a combined final decision.

### 2. Show the classification output and the metrics used such as accuracy and precision

Status: Partially satisfied

The system now shows:

- trained model prediction
- trained model confidence
- saved evaluation metrics when a trained model has been generated
- source score
- evidence score
- bias score
- final credibility score

However, the evaluation metrics only become available after training the baseline classifier on a labeled dataset.

Until the training step is completed, the repository does not yet contain final benchmark values for:

- accuracy
- precision
- recall
- F1-score

The repository now includes a training and evaluation pipeline, but the actual reported scores depend on the dataset you train on locally.

### 3. Explain how the model detects misleading content and what features it relies on

Status: Satisfied

The implementation relies on the following signals:

- source reliability tier
- extracted factual claims
- bias and framing analysis
- external fact-check records
- corroboration from trusted domains
- weighted aggregation across source, evidence, and bias

## Strengths

- End-to-end frontend and backend workflow
- Explainable output through claim-level reasoning
- Use of external fact-check evidence
- Clear credibility breakdown for the user

## Current Gaps

- Baseline classifier must still be trained locally before metrics appear in the app
- Benchmark results are not committed yet because they depend on your chosen dataset split

## Recommended Next Step

To fully satisfy the stated judging criteria, the next improvement should be:

1. Train the baseline classifier on `Fake.csv` and `True.csv`.
2. Save the resulting accuracy, precision, recall, and F1-score.
3. Commit the final metric table and screenshots for the judges.

## License

This project is intended for educational and research use.

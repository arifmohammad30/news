# News Veracity Detector

## Abstract

News Veracity Detector is a hybrid fake-news analysis system designed to help users evaluate the credibility of a news article through both machine learning and evidence-based verification. The platform combines a trained text classifier with a live verification workflow that extracts claims, analyzes framing and bias, checks trusted external fact-check sources, and generates a transparent credibility report.

The goal of the project is not only to classify an article as likely real or fake, but also to explain why the system reached that conclusion.

## Problem Statement

The spread of misleading and fabricated news has a direct impact on public opinion and decision-making. A practical detection system must do more than assign a label. It should also surface the signals behind the decision, such as writing style, framing, source trust, and external evidence.

This project addresses that need by combining:

- a trained baseline fake-news classifier for measurable prediction
- an explainable verification workflow for claim-level evidence and reasoning

## Project Objective

The system is designed to satisfy three major goals:

1. Classify a news article as likely real or fake.
2. Show measurable model outputs and evaluation metrics.
3. Explain which features and evidence influenced the final result.

## Core Idea

The project uses a hybrid architecture:

- **Trained model layer**: a TF-IDF + Logistic Regression classifier predicts `Real` or `Fake` and provides measurable evaluation metrics such as accuracy, precision, recall, and F1-score.
- **Verification layer**: an AI-assisted pipeline extracts claims, detects framing and bias, checks Google Fact Check results, searches trusted domains for corroboration, and computes an explainable credibility score.

This combination makes the system stronger than a pure black-box classifier or a pure rules-and-search workflow.

## System Workflow

```mermaid
flowchart TD
    A[User submits article URL or text] --> B[Frontend collects input]
    B --> C[Backend receives request]
    C --> D[Article extraction and cleaning]
    D --> E[Trained classifier prediction]
    D --> F[Claim extraction and bias analysis]
    F --> G[Fact-check lookup]
    F --> H[Trusted-source corroboration search]
    G --> I[Evidence synthesis]
    H --> I
    I --> J[Credibility score calculation]
    E --> K[Combined decision logic]
    J --> K
    K --> L[Frontend displays final report]
```

## Architecture

```mermaid
flowchart LR
    U[User] --> FE[React Frontend]
    FE --> API[FastAPI Backend]
    API --> ML[Baseline Classifier]
    API --> CRAWL[Crawl4AI]
    API --> LLM[Together AI]
    API --> FACT[Google Fact Check API]
    API --> SEARCH[Trusted Source Search]
    ML --> API
    CRAWL --> API
    LLM --> API
    FACT --> API
    SEARCH --> API
    API --> FE
```

## What The System Does

1. Accepts a news article URL or pasted article text.
2. Extracts and cleans article content.
3. Predicts `Real` or `Fake` using a trained baseline classifier.
4. Assigns a publisher reliability tier based on domain reputation.
5. Uses Together AI to extract factual claims and generate a bias report.
6. Uses the Google Fact Check API to look for published fact-check evidence.
7. Searches trusted sources for corroborating material.
8. Synthesizes evidence into claim-level verdicts.
9. Computes a credibility score from source trust, evidence, and bias.
10. Produces a combined final decision for the user.

## Features Used By The System

The model and workflow rely on the following signals:

- article text content
- writing-style patterns captured through TF-IDF text features
- source reliability tier
- extracted factual claims
- bias and framing analysis
- external fact-check results
- corroboration from trusted domains
- weighted score aggregation across source, evidence, and bias

## Outputs Shown To The User

The frontend displays:

- trained model prediction
- trained model confidence
- evaluation metrics when classifier artifacts exist
- combined final decision
- verification verdict
- final credibility score
- source, evidence, and bias score breakdown
- publisher reliability tier
- bias report
- claim-by-claim verification results
- evidence snippets

## Technology Stack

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

## Active Repository Structure

```text
news/
  Backend/
    api.py
    final_main.py
    ml_classifier.py
    train_classifier.py
    evaluate_classifier.py
    start_backend.ps1
    requirements.txt
    .env.example
  Fronted/
    src/
    start_frontend.ps1
    package.json
    .env.example
  datasets/
    Fake.csv
    True.csv
```

## Backend Responsibilities

The backend currently has two major responsibilities.

### 1. Trained Classifier

The baseline classifier uses:

- TF-IDF text vectorization
- Logistic Regression classification
- automatic metric generation

Artifacts generated by training:

- `fake_news_model.joblib`
- `fake_news_vectorizer.joblib`
- `evaluation_metrics.json`

### 2. Verification Pipeline

The live verification workflow does the following:

1. Extract article content.
2. Identify major factual claims.
3. Estimate article framing and bias.
4. Query fact-check evidence.
5. Search trusted domains for corroboration.
6. Produce verdicts for each extracted claim.
7. Compute a final credibility score.

## Dataset

The repository already includes the training dataset under `news/datasets`:

- `Fake.csv`
- `True.csv`

This dataset is used for the trained fake-news classification component.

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

### Run From The `news` Folder

If the terminal is already inside the `news` folder:

```powershell
cd .\Backend
powershell -ExecutionPolicy Bypass -File .\start_backend.ps1 -InstallBrowser -VenvPath C:\nvd-backend-venv
```

Open a second terminal from the same `news` folder:

```powershell
cd .\Fronted
powershell -ExecutionPolicy Bypass -File .\start_frontend.ps1
```

### What The Backend Script Does

The backend startup script:

1. creates a short-path virtual environment to avoid Windows long-path installation failures
2. installs backend dependencies
3. automatically trains the baseline classifier if dataset files exist and model artifacts are missing
4. optionally installs Chromium for Crawl4AI
5. starts the FastAPI backend

### URLs

- Backend API: `http://localhost:8000`
- Backend docs: `http://localhost:8000/docs`
- Frontend app: `http://localhost:5173`

## API Endpoints

- `POST /analyze`: starts an article analysis job
- `GET /results/{request_id}`: returns processing status or the completed report

## Judge-Facing Deliverable Mapping

### 1. AI model to classify news as fake or real

**Supported**

The project includes a trained baseline classifier that predicts `Fake` or `Real`. In parallel, the verification workflow produces its own evidence-based verdict and contributes to the combined final decision.

### 2. Classification output and metrics such as accuracy and precision

**Supported after training artifacts are generated**

The classifier pipeline computes and stores:

- accuracy
- precision
- recall
- F1-score
- confusion matrix

These are then exposed through the backend response and displayed in the frontend once the classifier has been trained.

### 3. Explanation of how misleading content is detected

**Supported**

The system explains its result through:

- source reliability
- extracted claims
- bias analysis
- fact-check evidence
- corroborating sources
- credibility score breakdown

## Why This Project Is Strong

- It combines quantitative classification with explainable verification.
- It does not rely on a single score or a single model.
- It exposes both prediction and evidence to the user.
- It is built as a complete application with frontend, backend, metrics, and live report generation.

## Current Limitations

- The baseline classifier is intentionally simple and designed for speed and reproducibility rather than state-of-the-art benchmark performance.
- The live verification workflow depends on external APIs and internet connectivity.
- Final metric values depend on the dataset split and the locally generated classifier artifacts.

## Future Improvements

- stronger classifier architectures
- additional linguistic features such as sentiment and clickbait detection
- persistent storage for reports and metrics
- better ensemble logic between classifier and verification outputs
- benchmark comparison against additional datasets

## License

This project is intended for educational and research use.

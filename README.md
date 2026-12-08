
# Financial News Intelligence Agent

[![CI Tests](https://github.com/skywan2002/financial-news-agent/actions/workflows/test.yml/badge.svg?branch=main)](https://github.com/skywan2002/financial-news-agent/actions/workflows/test.yml)
![Python](https://img.shields.io/badge/Python-3.14-blue)
![Power BI](https://img.shields.io/badge/Power%20BI-Dashboard-F2C811)
![Testing](https://img.shields.io/badge/Pytest-73%20Tests-green)

## Project Overview

An LLM-powered financial news intelligence system that transforms
unstructured financial news into structured analytical data through
automated classification, sentiment analysis, asset identification,
risk assessment, and data visualization.

The project integrates Python, large language models, data validation,
relational data transformation, Power BI, and automated testing into
an end-to-end financial analytics pipeline.

## Dashboard Preview

### Global News Overview

![Global News Overview](screenshots/global_news_overview.png)

- Total news volume
- Sentiment distribution
- News category distribution
- Daily news processing trends
- Interactive date and category filters

### Asset Impact & Risk Analysis

![Asset Impact and Risk](screenshots/asset_impact_risk.png)

- Asset-level news exposure
- Sentiment distribution by associated asset
- Risk level distribution
- High-risk news monitoring
- Interactive asset and risk filters

## Key Features

- LLM-powered financial news analysis
- Structured JSON extraction and validation
- Financial sentiment and risk classification
- Financial asset identification and normalization
- SHA-256-based news deduplication
- Relational CSV data storage
- Interactive Power BI dashboards
- 73 automated Pytest test cases
- GitHub Actions continuous integration

## System Architecture

```mermaid
flowchart TD
    A[Financial News Input] --> B[Duplicate Detection]
    B --> C[LLM Analysis]
    C --> D[Structured JSON]
    D --> E[Asset Normalization and Validation]
    E --> F[Pandas Data Transformation]
    F --> G[news_analysis.csv]
    F --> H[news_assets.csv]
    G --> I[Power BI Data Model]
    H --> I
    I --> J[Global News Overview]
    I --> K[Asset Impact and Risk Dashboard]

    L[Pytest] -.-> E
    L -.-> F
    M[GitHub Actions CI] --> L
```

## Technology Stack

| Component | Technology |
|---|---|
| Programming | Python |
| LLM Integration | Google Gemini API |
| Data Processing | Pandas |
| Data Storage | CSV |
| Data Visualization | Power BI |
| Data Modeling | One-to-Many Relationships |
| Automated Testing | Pytest |
| Continuous Integration | GitHub Actions |
| Version Control | Git and GitHub |

## Data Pipeline

The system processes financial news through the following stages:

1. Accept financial news through a command-line interface.
2. Generate a unique news identifier using SHA-256.
3. Check whether the news has already been processed.
4. Analyze the news using an LLM.
5. Parse and validate the structured response.
6. Normalize financial asset identifiers.
7. Transform the results into relational tables.
8. Store the validated data in CSV files.
9. Refresh Power BI dashboards for interactive analysis.

## Data Model

The pipeline separates news-level information from asset-level
associations to support one-to-many relationships.

### news_analysis.csv

| Column | Description |
|---|---|
| news_id | Unique SHA-256 news identifier |
| processed_at | Processing timestamp in UTC |
| category | Financial news category |
| sentiment | Overall news sentiment |
| risk_level | Estimated risk classification |
| summary | LLM-generated news summary |
| impact_rationale | Explanation of potential financial impact |

### news_assets.csv

| Column | Description |
|---|---|
| news_id | Reference to the news identifier |
| asset | Associated financial asset |

```mermaid
erDiagram
    NEWS_ANALYSIS ||--o{ NEWS_ASSETS : contains
    NEWS_ANALYSIS {
        string news_id PK
        datetime processed_at
        string category
        string sentiment
        string risk_level
        string summary
        string impact_rationale
    }
    NEWS_ASSETS {
        string news_id FK
        string asset
    }
```

## Classification Schema

| Dimension | Supported Values |
|---|---|
| Category | Monetary Policy, Macroeconomics, Corporate, Geopolitics, Crypto |
| Sentiment | Positive, Neutral, Negative |
| Risk Level | Low, Medium, High |
| Assets | BTC, ETH, Gold, S&P 500, NASDAQ, USD, US Treasury, Nvidia |

## Getting Started

### Prerequisites

- Python 3.14 (developed using Python 3.14.5)
- Git
- Google Gemini API key
- Power BI Desktop (for dashboard visualization)

### 1. Clone the Repository

```bash
git clone https://github.com/skywan2002/financial-news-agent.git
cd financial-news-agent
```

### 2. Create a Virtual Environment

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```powershell
python -m pip install -r requirements.txt
```

### 4. Configure Environment Variables

```powershell
Copy-Item .env.example .env
```

Open `.env` and replace the placeholder with your own API key.

```env
GEMINI_API_KEY=your_api_key_here
```

Never commit API keys or other credentials to version control.

### 5. Run the Application

```powershell
python app.py
```

Paste a financial news article into the terminal and enter `END`
on a new line to submit it for analysis.

The validated results are stored in:

- `data/news_analysis.csv`
- `data/news_assets.csv`

### 6. Open the Power BI Dashboard

Open:

`powerbi/Financial_News_Intelligence.pbix`

If necessary, update the CSV source paths through Power BI's
Data Source Settings to match your local repository location.

Select Refresh to load the latest processed news.

## Automated Testing

The project includes 73 automated test cases covering:

- Required JSON fields and input validation
- Sentiment and risk classification constraints
- Financial asset validation and normalization
- SHA-256 identifier generation
- Data transformation and relational integrity
- CSV storage and duplicate detection
- Invalid inputs and exception handling

Run the test suite:

```powershell
python -m pytest -v
```

Verified test result during development:

```text
73 passed
```

Temporary directories and mocked file paths are used to isolate
pipeline tests from existing dashboard data.

The test pass rate does not represent LLM classification accuracy
or code coverage.

## Continuous Integration

GitHub Actions automatically runs the test suite on pushes
and pull requests targeting the main branch.

```mermaid
flowchart LR
    A[Push or Pull Request] --> B[GitHub Actions]
    B --> C[Set Up Python]
    C --> D[Install Dependencies]
    D --> E[Run Pytest]
    E --> F{Test Result}
    F -->|Pass| G[Successful CI]
    F -->|Fail| H[Failed CI]
```

CI failure detection was also verified using an intentionally
failing test on a temporary development branch.

## End-to-End Integration Testing

Manual integration testing was performed using financial news
to verify the complete application workflow.

| Test Scenario | Result |
|---|---|
| Financial news processing | Passed |
| Structured response parsing | Passed |
| Data validation and CSV storage | Passed |
| Duplicate news detection | Passed |
| Empty input handling | Passed |
| Invalid analysis rejection | Passed |
| Existing CSV integrity verification | Passed |
| Power BI data refresh | Passed |
| Dashboard filter interactions | Passed |
| Automated regression testing | Passed |

SHA-256 file hashes were compared before and after submitting
invalid analysis data to verify that existing CSV contents
remained unchanged in the tested scenario.

## Repository Structure

```text
financial-news-agent/
├── .github/
│   └── workflows/
│       └── test.yml
├── data/
│   ├── news_analysis.csv
│   └── news_assets.csv
├── powerbi/
│   └── Financial_News_Intelligence.pbix
├── screenshots/
│   ├── global_news_overview.png
│   └── asset_impact_risk.png
├── tests/
│   ├── test_assets.py
│   ├── test_pipeline.py
│   └── test_validation.py
├── agent.py
├── app.py
├── pipeline.py
├── tools.py
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Limitations

- LLM-generated classifications may contain inaccuracies.
- Asset identification may include inferred market associations
  rather than explicitly mentioned assets.
- Sentiment is evaluated at the news level rather than independently
  for each asset.
- The current classification schema covers a limited set of
  categories and financial assets.
- Hash-based deduplication does not detect semantically similar
  articles with different wording.
- CSV storage does not provide transactional guarantees across
  multiple files.
- News input and Power BI refresh are currently manual.
- Processing timestamps represent ingestion time rather than
  original publication time.
- Model accuracy has not yet been benchmarked against a
  human-labeled evaluation dataset.

## Future Improvements

- Automated news ingestion through RSS feeds and APIs
- SQLite or PostgreSQL database integration
- Transactional data storage
- Semantic news deduplication
- Asset-specific sentiment analysis
- LLM evaluation using human-labeled financial news
- Retrieval-Augmented Generation (RAG) for historical news analysis
- Streamlit-based interactive application
- Enhanced API retry and monitoring mechanisms

## Disclaimer

This project is intended for educational, research, and portfolio
demonstration purposes. LLM-generated financial analysis should
not be interpreted as investment advice or a prediction of
actual market returns.

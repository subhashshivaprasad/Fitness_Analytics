# Fitness Analytics — Python · Power BI · SQL Server

A complete, portfolio-ready analytics project that demonstrates:
- **Data ingestion + cleaning** (Python, SQL Server)
- **Trend analysis** (SQL views, DAX measures)
- **Predictive modeling for recommendation accuracy** (Python, scikit-learn)
- **Business-facing BI dashboard** (Power BI with sample DAX + theme)

> In this reproducible setup with synthetic data, the model improves recommendation accuracy vs. a naive baseline by ~**25%** (measured as accuracy uplift).

## Repo Structure

```
.
├── README.md
├── LICENSE
├── data/
│   ├── raw/synthetic_fitness.csv
│   └── processed/ (created by scripts)
├── notebooks/ (optional place for ad-hoc EDA)
├── python/
│   ├── requirements.txt
│   ├── etl/
│   │   ├── clean_transform.py
│   │   └── ingest_to_sql.py
│   ├── modeling/
│   │   ├── train_model.py
│   │   └── evaluate.py
│   └── dashboard/api.py
├── powerbi/
│   ├── README.md
│   └── theme.json
├── sql/
│   ├── 01_create_db.sql
│   ├── 02_create_tables.sql
│   ├── 03_load_sample_data.sql
│   └── 04_views_procs.sql
└── .github/workflows/ci.yml
```

## Quickstart

### 1) Python environment
```bash
cd python
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
```

### 2) Generate/recreate data artifacts (optional)
Data is already included in `data/raw/synthetic_fitness.csv`.
You can re-clean and create processed artifacts:
```bash
python etl/clean_transform.py
```

### 3) (Optional) Load into SQL Server
- Create a SQL Server instance (local or container).
- Run the scripts in `sql/` in order: `01_*` → `04_*`.
- Then run `python etl/ingest_to_sql.py` to bulk insert from CSV (update connection string env vars first).

### 4) Train and evaluate model
```bash
python modeling/train_model.py
python modeling/evaluate.py
```
Outputs are saved to `data/processed/` including `model.joblib`, `metrics.json`, and `feature_importance.csv`.

### 5) Serve a tiny prediction API (for demo)
```bash
uvicorn dashboard.api:app --reload
```
Hit `http://127.0.0.1:8000/docs` for interactive Swagger.

### 6) Power BI
- Open Power BI Desktop.
- Import `data/processed/modeling_dataset.csv` (or connect to SQL views).
- Copy/paste the DAX measures from `powerbi/README.md` and apply `powerbi/theme.json`.
- Publish to Power BI Service if desired.

## Tech Highlights
- Clean data pipeline with Pandas.
- Reproducible modeling (train/test split, metrics, feature importances).
- CI workflow for linting and tests to ensure quality.
- SQL views/stored procs to centralize business logic.
- Power BI theme + sample DAX for trend KPIs.

## Claim & Repro
The included code evaluates a baseline (majority-class) classifier vs. a Gradient Boosting model. With the provided synthetic data seed, the model yields an **accuracy uplift** ≈ 25% over baseline. Exact values may vary slightly if you regenerate data.

## License
MIT — Do anything you want; see `LICENSE`.

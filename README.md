# Credit Card Fraud Detection — Analytics Case Study

URL:🔗 **[View the live interactive dashboard](https://yadhukrishna2001.github.io/fraud-detection-analytics/dashboard.html)**

End-to-end fraud detection pipeline built on 284,807 real anonymized card transactions
(Kaggle / ULB Machine Learning Group dataset), covering SQL exploration, class-imbalance-aware
ML modeling, and a decision-ready dashboard.

Built as a portfolio project for the American Express Credit & Fraud Risk Apprenticeship application.

## Results

| Model | Precision | Recall | F1 | ROC-AUC |
|---|---|---|---|---|
| Logistic Regression (baseline) | 5.5% | 89.0% | 0.104 | 0.971 |
| **Random Forest** | **87.0%** | **73.7%** | **0.798** | **0.957** |

Class-weighted Logistic Regression catches 89% of fraud but generates 1,799 false positives
per ~71K test transactions — an unusable alert volume for a real fraud queue. Random Forest
with balanced subsampling resolves that tradeoff: 87% precision and 74% recall, with only
13 false positives.

## Key findings

- **Time-of-day risk**: fraud rate spikes to 1.05%–1.71% between 2:00–4:00 AM, roughly
  6–10x the 0.17% baseline.
- **Amount-based risk**: zero-value transactions carry a 1.48% fraud rate (8.6x baseline),
  consistent with card-testing behavior. Very large transactions (500+) are also elevated (0.38%).
- **Data quality**: 1,081 exact-duplicate rows were found and removed before modeling — an
  unflagged issue that would have silently skewed the reported fraud rate and training data.

## Pipeline

```
creditcard.csv → SQLite (fraud.db) → SQL exploration → scikit-learn models → dashboard
```

1. **`build_database.py`** — loads the CSV into a SQLite database
2. **`exploration_queries.sql`** / **`run_queries.py`** — SQL analysis: fraud rate by hour,
   by amount bucket, data quality checks (duplicates, zero-amount transactions)
3. **`train_model.py`** — trains Logistic Regression (baseline) and Random Forest (main model)
   with class-weight balancing to handle the 0.17% fraud rate; evaluates on precision, recall,
   F1, and ROC-AUC (not accuracy, which is meaningless at this imbalance); saves `model_results.json`
4. **`dashboard.html`** — interactive dashboard summarizing all findings (open directly in a browser)
5. **`Fraud_Detection_Case_Study.docx`** — one-page written case study

## Tech stack

SQL (SQLite) · Python (pandas, scikit-learn) · Chart.js

## Dataset

[Credit Card Fraud Detection](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud) —
ULB Machine Learning Group, via Kaggle. Not included in this repo (98MB); see
`Local_Setup_Guide.md` for download instructions.

## Running it locally

See [`Local_Setup_Guide.md`](Local_Setup_Guide.md) for full step-by-step setup instructions
(Python, VS Code, virtual environment, dataset download, running each script).

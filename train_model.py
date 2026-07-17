"""
Credit Card Fraud Detection - Model Training & Evaluation
============================================================
Dataset: Kaggle Credit Card Fraud Detection (284,807 transactions, 492 fraud)
Approach: Logistic Regression (baseline) + Random Forest (main model),
          both trained with class-weight balancing to handle the severe
          492/284807 = 0.17% fraud rate.
"""

import pandas as pd
import numpy as np
import json
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import (
    precision_score, recall_score, f1_score, roc_auc_score,
    confusion_matrix, precision_recall_curve, roc_curve, classification_report
)

RANDOM_STATE = 42

# ---- Load data ----
df = pd.read_csv('creditcard.csv')

# Drop exact duplicate rows found during SQL data-quality check
before = len(df)
df = df.drop_duplicates()
after = len(df)
print(f"Dropped {before - after} duplicate rows ({before} -> {after})")

X = df.drop(columns=['Class'])
y = df['Class']

# Scale Amount and Time (V1-V28 are already PCA-scaled from the source dataset)
scaler = StandardScaler()
X[['Amount', 'Time']] = scaler.fit_transform(X[['Amount', 'Time']])

# ---- Train/test split (stratified to preserve fraud ratio in both sets) ----
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=RANDOM_STATE, stratify=y
)
print(f"Train: {X_train.shape[0]} rows ({y_train.sum()} fraud)")
print(f"Test:  {X_test.shape[0]} rows ({y_test.sum()} fraud)")

results = {}

def evaluate(name, model, X_test, y_test, y_prob):
    y_pred = model.predict(X_test)
    precision = precision_score(y_test, y_pred)
    recall = recall_score(y_test, y_pred)
    f1 = f1_score(y_test, y_pred)
    roc_auc = roc_auc_score(y_test, y_prob)
    cm = confusion_matrix(y_test, y_pred).tolist()
    print(f"\n--- {name} ---")
    print(f"Precision: {precision:.4f}  Recall: {recall:.4f}  F1: {f1:.4f}  ROC-AUC: {roc_auc:.4f}")
    print("Confusion matrix [[TN, FP],[FN, TP]]:", cm)
    return {
        'precision': round(precision, 4),
        'recall': round(recall, 4),
        'f1': round(f1, 4),
        'roc_auc': round(roc_auc, 4),
        'confusion_matrix': cm,
    }

# ---- Model 1: Logistic Regression (baseline, class_weight='balanced') ----
logreg = LogisticRegression(class_weight='balanced', max_iter=1000, random_state=RANDOM_STATE)
logreg.fit(X_train, y_train)
logreg_prob = logreg.predict_proba(X_test)[:, 1]
results['logistic_regression'] = evaluate('Logistic Regression', logreg, X_test, y_test, logreg_prob)

# ---- Model 2: Random Forest (main model, class_weight='balanced_subsample') ----
rf = RandomForestClassifier(
    n_estimators=200,
    max_depth=12,
    class_weight='balanced_subsample',
    random_state=RANDOM_STATE,
    n_jobs=-1
)
rf.fit(X_train, y_train)
rf_prob = rf.predict_proba(X_test)[:, 1]
results['random_forest'] = evaluate('Random Forest', rf, X_test, y_test, rf_prob)

# ---- Feature importance (Random Forest) ----
importances = pd.Series(rf.feature_importances_, index=X.columns).sort_values(ascending=False)
top_features = importances.head(10).round(4).to_dict()
print("\nTop 10 features by importance:")
print(importances.head(10))

# ---- Precision-Recall and ROC curve data (for dashboard) ----
prec_curve, rec_curve, pr_thresh = precision_recall_curve(y_test, rf_prob)
fpr, tpr, roc_thresh = roc_curve(y_test, rf_prob)

# Downsample curve points for compact dashboard embedding
def downsample(arr, n=50):
    idx = np.linspace(0, len(arr) - 1, min(n, len(arr))).astype(int)
    return arr[idx].tolist()

curve_data = {
    'pr_curve': {'precision': downsample(prec_curve), 'recall': downsample(rec_curve)},
    'roc_curve': {'fpr': downsample(fpr), 'tpr': downsample(tpr)},
}

# ---- Save everything for the dashboard ----
output = {
    'dataset_summary': {
        'total_transactions': int(before),
        'duplicates_removed': int(before - after),
        'final_transactions': int(after),
        'fraud_count': int(y.sum()),
        'fraud_rate_pct': round(100 * y.sum() / after, 4),
        'train_size': int(X_train.shape[0]),
        'test_size': int(X_test.shape[0]),
    },
    'model_results': results,
    'top_features': top_features,
    'curve_data': curve_data,
}

with open('model_results.json', 'w') as f:
    json.dump(output, f, indent=2)

print("\nSaved model_results.json")

-- ============================================================
-- Credit Card Fraud Detection: Exploratory SQL Queries
-- Dataset: 284,807 transactions, 492 confirmed fraud cases
-- ============================================================

-- 1. Overall fraud rate
SELECT
    COUNT(*) AS total_transactions,
    SUM(Class) AS fraud_count,
    ROUND(100.0 * SUM(Class) / COUNT(*), 4) AS fraud_rate_pct
FROM transactions;

-- 2. Transaction amount comparison: fraud vs legitimate
SELECT
    Class,
    COUNT(*) AS n_transactions,
    ROUND(AVG(Amount), 2) AS avg_amount,
    ROUND(MIN(Amount), 2) AS min_amount,
    ROUND(MAX(Amount), 2) AS max_amount
FROM transactions
GROUP BY Class;

-- 3. Fraud rate by transaction amount bucket
SELECT
    CASE
        WHEN Amount = 0 THEN '0 (zero-value)'
        WHEN Amount <= 10 THEN '0-10'
        WHEN Amount <= 50 THEN '10-50'
        WHEN Amount <= 100 THEN '50-100'
        WHEN Amount <= 500 THEN '100-500'
        ELSE '500+'
    END AS amount_bucket,
    COUNT(*) AS n_transactions,
    SUM(Class) AS fraud_count,
    ROUND(100.0 * SUM(Class) / COUNT(*), 4) AS fraud_rate_pct
FROM transactions
GROUP BY amount_bucket
ORDER BY MIN(Amount);

-- 4. Fraud rate by hour of day (Time is seconds elapsed from first transaction)
SELECT
    CAST((Time / 3600) % 24 AS INTEGER) AS hour_of_day,
    COUNT(*) AS n_transactions,
    SUM(Class) AS fraud_count,
    ROUND(100.0 * SUM(Class) / COUNT(*), 4) AS fraud_rate_pct
FROM transactions
GROUP BY hour_of_day
ORDER BY hour_of_day;

-- 5. Zero-amount transactions (potential data quality flag)
SELECT
    COUNT(*) AS zero_amount_transactions,
    SUM(Class) AS fraud_among_zero_amount
FROM transactions
WHERE Amount = 0;

-- 6. Duplicate row check (data quality)
SELECT COUNT(*) AS total_rows,
       COUNT(DISTINCT Time || '-' || Amount || '-' || V1 || '-' || V2) AS distinct_rows
FROM transactions;


-- QUERY 1: Total transactions
SELECT COUNT(*) AS total_transactions
FROM read_csv_auto('data/creditcard.csv');


-- QUERY 2: Normal vs Fraud transactions
SELECT
    Class,
    COUNT(*) AS total_transactions
FROM read_csv_auto('data/creditcard.csv')
GROUP BY Class
ORDER BY Class;


-- QUERY 3: Fraud percentage
SELECT
    ROUND(
        SUM(CASE WHEN Class = 1 THEN 1 ELSE 0 END) * 100.0
        / COUNT(*), 3
    ) AS fraud_percentage
FROM read_csv_auto('data/creditcard.csv');


-- QUERY 4: Missing values
SELECT
    COUNT(*) AS total_records,
    COUNT(*) - COUNT(Amount) AS missing_amount,
    COUNT(*) - COUNT(Time) AS missing_time,
    COUNT(*) - COUNT(Class) AS missing_class
FROM read_csv_auto('data/creditcard.csv');


-- QUERY 5: Transaction amount statistics
SELECT
    Class,
    COUNT(*) AS transactions,
    ROUND(AVG(Amount), 2) AS average_amount,
    ROUND(MEDIAN(Amount), 2) AS median_amount,
    ROUND(MIN(Amount), 2) AS minimum_amount,
    ROUND(MAX(Amount), 2) AS maximum_amount
FROM read_csv_auto('data/creditcard.csv')
GROUP BY Class
ORDER BY Class;


--Fraud by transaction amount
SELECT
    CASE
        WHEN Amount < 1 THEN 'Under $1'
        WHEN Amount < 10 THEN '$1 - $9'
        WHEN Amount < 100 THEN '$10 - $99'
        WHEN Amount < 500 THEN '$100 - $499'
        ELSE '$500+'
    END AS amount_band,

    COUNT(*) AS total_transactions,

    SUM(Class) AS fraud_transactions,

    ROUND(AVG(Class) * 100, 3) AS fraud_rate_pct

FROM read_csv_auto('data/creditcard.csv')

GROUP BY amount_band

ORDER BY
    CASE amount_band
        WHEN 'Under $1' THEN 1
        WHEN '$1 - $9' THEN 2
        WHEN '$10 - $99' THEN 3
        WHEN '$100 - $499' THEN 4
        ELSE 5
    END;


--Fraud by hour

SELECT
    CAST(FLOOR(Time / 3600) % 24 AS INTEGER)
        AS hour_of_day,

    COUNT(*) AS total_transactions,

    SUM(Class) AS fraud_transactions,

    ROUND(AVG(Class) * 100, 3)
        AS fraud_rate_pct

FROM read_csv_auto('data/creditcard.csv')

GROUP BY hour_of_day

ORDER BY hour_of_day;


--Identify the strongest fraud signals

SELECT
    'V14' AS feature,
    ROUND(AVG(CASE WHEN Class = 1 THEN V14 END), 3)
        AS fraud_average,
    ROUND(AVG(CASE WHEN Class = 0 THEN V14 END), 3)
        AS normal_average
FROM read_csv_auto('data/creditcard.csv')

UNION ALL

SELECT
    'V17',
    ROUND(AVG(CASE WHEN Class = 1 THEN V17 END), 3),
    ROUND(AVG(CASE WHEN Class = 0 THEN V17 END), 3)
FROM read_csv_auto('data/creditcard.csv')

UNION ALL

SELECT
    'V12',
    ROUND(AVG(CASE WHEN Class = 1 THEN V12 END), 3),
    ROUND(AVG(CASE WHEN Class = 0 THEN V12 END), 3)
FROM read_csv_auto('data/creditcard.csv')

UNION ALL

SELECT
    'V10',
    ROUND(AVG(CASE WHEN Class = 1 THEN V10 END), 3),
    ROUND(AVG(CASE WHEN Class = 0 THEN V10 END), 3)
FROM read_csv_auto('data/creditcard.csv');



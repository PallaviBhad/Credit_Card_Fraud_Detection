
-- QUERY 1: Overall fraud KPIs

SELECT
    COUNT(*) AS total_transactions,

    SUM(Class) AS total_fraud,

    COUNT(*) - SUM(Class) AS normal_transactions,

    ROUND(AVG(Class) * 100, 3)
        AS fraud_percentage,

    ROUND(SUM(Amount), 2)
        AS total_transaction_value

FROM read_csv_auto('data/creditcard.csv');


-- QUERY 2: Risk category distribution

WITH scored AS (
    SELECT
        Class,

        CASE
            WHEN
                (CASE WHEN V14 < -4 THEN 1 ELSE 0 END
                + CASE WHEN V17 < -3 THEN 1 ELSE 0 END
                + CASE WHEN V12 < -4 THEN 1 ELSE 0 END
                + CASE WHEN V10 < -3 THEN 1 ELSE 0 END) >= 3
            THEN 'High Risk'

            WHEN
                (CASE WHEN V14 < -4 THEN 1 ELSE 0 END
                + CASE WHEN V17 < -3 THEN 1 ELSE 0 END
                + CASE WHEN V12 < -4 THEN 1 ELSE 0 END
                + CASE WHEN V10 < -3 THEN 1 ELSE 0 END) >= 2
            THEN 'Medium Risk'

            ELSE 'Low Risk'
        END AS risk_category

    FROM read_csv_auto('data/creditcard.csv')
)

SELECT
    risk_category,
    COUNT(*) AS total_transactions,
    SUM(Class) AS fraud_transactions,
    ROUND(AVG(Class) * 100, 2) AS fraud_rate_pct

FROM scored
GROUP BY risk_category
ORDER BY
    CASE risk_category
        WHEN 'High Risk' THEN 1
        WHEN 'Medium Risk' THEN 2
        ELSE 3
    END;


-- QUERY 3: Fraud by transaction amount

SELECT
    CASE
        WHEN Amount < 1 THEN 'Under $1'
        WHEN Amount < 10 THEN '$1-$9'
        WHEN Amount < 100 THEN '$10-$99'
        WHEN Amount < 500 THEN '$100-$499'
        ELSE '$500+'
    END AS amount_band,

    COUNT(*) AS transactions,
    SUM(Class) AS fraud_cases,

    ROUND(AVG(Class) * 100, 3)
        AS fraud_rate_pct

FROM read_csv_auto('data/creditcard.csv')

GROUP BY amount_band

ORDER BY fraud_rate_pct DESC;


-- QUERY 4: Transactions requiring investigation

WITH scored AS (
    SELECT
        *,
        (
            CASE WHEN V14 < -4 THEN 1 ELSE 0 END
            + CASE WHEN V17 < -3 THEN 1 ELSE 0 END
            + CASE WHEN V12 < -4 THEN 1 ELSE 0 END
            + CASE WHEN V10 < -3 THEN 1 ELSE 0 END
        ) AS risk_points

    FROM read_csv_auto('data/creditcard.csv')
)

SELECT
    COUNT(*) AS flagged_transactions,

    SUM(Class) AS actual_fraud,

    COUNT(*) - SUM(Class) AS legitimate_transactions

FROM scored

WHERE risk_points >= 2;

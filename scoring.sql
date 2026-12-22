
SELECT
    Class,
    Amount,
    V14,
    V17,
    V12,
    V10,

    (CASE WHEN V14 < -4 THEN 1 ELSE 0 END
     + CASE WHEN V17 < -3 THEN 1 ELSE 0 END
     + CASE WHEN V12 < -4 THEN 1 ELSE 0 END
     + CASE WHEN V10 < -3 THEN 1 ELSE 0 END
    ) AS risk_points

FROM read_csv_auto('data/creditcard.csv');

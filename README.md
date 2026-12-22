\# Credit Card Fraud Detection Using SQL and Python



\## Project Overview



Credit card fraud is a major challenge in the financial industry, especially when fraudulent transactions make up only a very small portion of overall activity.



This project focuses on analyzing credit card transactions and identifying potentially fraudulent activity using SQL, Python, and machine learning. It combines data exploration, SQL-based analysis, rule-based risk scoring, and classification models to understand transaction patterns and evaluate different fraud detection approaches.



The analysis is performed on a highly imbalanced dataset containing \*\*284,807 transactions, with only 492 identified as fraudulent\*\*.



The main goal is to explore how data analytics and machine learning can help detect suspicious transactions while keeping false alerts under control.



\## Technologies and Tools



The following technologies were used throughout the project:



\- \*\*Python\*\* – Data analysis and model development

\- \*\*SQL\*\* – Transaction analysis and fraud pattern identification

\- \*\*Pandas and NumPy\*\* – Data manipulation and numerical operations

\- \*\*Matplotlib and Seaborn\*\* – Data visualization

\- \*\*Scikit-learn\*\* – Machine learning and model evaluation

\- \*\*DuckDB\*\* – Running SQL queries on transaction data

\- \*\*Logistic Regression\*\* – Classification model

\- \*\*Random Forest\*\* – Ensemble classification model

\- \*\*PowerShell\*\* – Running project scripts and commands

\- \*\*Git and GitHub\*\* – Version control and project management



\## Dataset Information



The project uses the publicly available \[Kaggle Credit Card Fraud Detection Dataset](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud).



It contains transactions made by European cardholders over a two-day period.



\### Dataset Summary



| Description | Value |

|---|---:|

| Total transactions | 284,807 |

| Legitimate transactions | 284,315 |

| Fraudulent transactions | 492 |

| Fraud percentage | 0.173% |

| Missing values in analyzed columns | 0 |



One of the main challenges with this dataset is the significant difference between legitimate and fraudulent transactions. Because fraud represents such a small percentage of the data, accuracy alone is not enough to judge whether a detection model performs well.



\## Project Workflow



The project was completed through the following stages:



1\. Explored the dataset and checked data quality.

2\. Used SQL queries to investigate transaction patterns.

3\. Analyzed transaction amounts across legitimate and fraudulent transactions.

4\. Examined fraud distribution across elapsed-time intervals.

5\. Created a rule-based system to assign fraud risk scores.

6\. Tested different thresholds to understand detection performance.

7\. Built SQL queries to summarize important fraud indicators.

8\. Created visualizations using Python.

9\. Developed a Logistic Regression classification model.

10\. Trained a Random Forest classification model.

11\. Compared both models using appropriate evaluation metrics.



\## Rule-Based Fraud Detection



Before developing machine learning models, I created a rule-based fraud detection approach using four anonymized transaction features:



\- V14

\- V17

\- V12

\- V10



These features were used to calculate risk scores and flag transactions that showed potentially suspicious patterns.



A scoring threshold of \*\*2\*\* was selected for the evaluation.



\### Results at Threshold 2



| Metric | Result |

|---|---:|

| Precision | 81.28% |

| Recall | 77.64% |

| F1-score | 79.42% |

| True Positives | 382 |

| False Positives | 88 |

| False Negatives | 110 |

| True Negatives | 284,227 |



The results show that the rule-based approach was able to identify a substantial proportion of fraudulent transactions while keeping false-positive alerts relatively low.



\## Machine Learning Models



To explore whether machine learning could improve fraud detection, I implemented two classification algorithms:



\- Logistic Regression

\- Random Forest



Both models were evaluated using the same set of performance metrics to understand their strengths and limitations.



\### Model Performance Comparison



| Metric | Logistic Regression | Random Forest |

|---|---:|---:|

| Accuracy | 97.55% | 99.94% |

| Precision | 6.10% | 84.21% |

| Recall | 91.84% | 81.63% |

| F1-score | 11.44% | 82.90% |

| PR-AUC | 71.90% | 84.79% |

| ROC-AUC | 97.21% | 97.99% |



\### Understanding the Results



The two models performed differently when it came to identifying fraudulent transactions.



\*\*Logistic Regression\*\*



\- Detected a larger proportion of fraudulent transactions.

\- Achieved a recall of 91.84%.

\- Had relatively low precision, meaning it generated many false-positive alerts.

\- Its F1-score was considerably lower because of the imbalance between precision and recall.



\*\*Random Forest\*\*



\- Provided a more balanced combination of precision and recall.

\- Achieved 84.21% precision and 81.63% recall.

\- Recorded an F1-score of 82.90%.

\- Outperformed Logistic Regression in both PR-AUC and ROC-AUC.



Based on these results, Random Forest provided the stronger overall balance between detecting fraud and reducing unnecessary alerts.



\### Why PR-AUC Matters



Since fraudulent transactions account for just 0.173% of the dataset, a model could achieve very high accuracy simply by predicting most transactions as legitimate.



For this reason, I also used \*\*Precision-Recall AUC (PR-AUC)\*\* to evaluate model performance.



PR-AUC provides a more useful view of how well a model identifies the minority class, particularly when fraudulent transactions are rare.



\## Data Visualizations



Several visualizations were created to make the analysis easier to understand and to highlight important patterns in the transaction data.



The project includes:



\- Distribution of legitimate and fraudulent transactions

\- Fraud patterns based on transaction amounts

\- Fraud distribution across different risk categories

\- Confusion matrix for the rule-based detection system

\- Confusion matrices for both machine learning models

\- Performance comparison between Logistic Regression and Random Forest



All generated charts and model comparison outputs are stored in the `outputs/` directory.



\## Project Folder Structure



```text

Credit\_Card\_Fraud\_Detection/

│

├── data/

│   └── creditcard.csv

│

├── outputs/

│   ├── 01\_transaction\_distribution.png

│   ├── 02\_fraud\_by\_amount.png

│   ├── 03\_fraud\_by\_risk.png

│   ├── 04\_confusion\_matrix.png

│   ├── 05\_ml\_confusion\_matrices.png

│   ├── 06\_ml\_model\_comparison.png

│   └── machine\_learning\_comparison.csv

│

├── exploration.sql

├── scoring.sql

├── dashboard.sql

│

├── run\_sql.py

├── run\_scoring.py

├── threshold\_analysis.py

├── run\_dashboard.py

├── dashboard\_visuals.py

├── machine\_learning.py

├── evaluation.py

├── test\_data.py

│

├── README.md

└── .gitignore

```



\## Business Objective



The purpose of this project is to understand how transaction data can be used to identify suspicious financial activity.



In a real-world banking environment, detecting fraud is only part of the challenge. Fraud detection systems also need to avoid generating too many false alerts, as these can create additional work for investigation teams and inconvenience legitimate customers.



By combining SQL analysis, rule-based scoring, and machine learning, this project explores different ways to approach that challenge.



\## Key Takeaways



Working on this project provided practical experience in several areas of data analytics and machine learning:



\- Writing SQL queries to investigate financial transaction data.

\- Cleaning and exploring large datasets using Python.

\- Identifying patterns in legitimate and fraudulent transactions.

\- Building a rule-based fraud scoring system.

\- Training and evaluating classification models.

\- Working with highly imbalanced datasets.

\- Comparing models using precision, recall, F1-score, PR-AUC, and ROC-AUC.

\- Creating visual reports to communicate analytical findings.



One important takeaway was that a high accuracy score does not necessarily mean a fraud detection model is effective. Precision and recall are equally important when the objective is to identify rare fraudulent transactions without overwhelming investigators with false alerts.



\## Conclusion



This project brought together SQL, Python, data visualization, and machine learning to explore credit card fraud detection from different perspectives.



The rule-based approach provided a straightforward way to flag suspicious transactions, while Logistic Regression and Random Forest offered more advanced classification techniques.



Among the two machine learning models, Random Forest achieved the best overall balance between precision and recall, while Logistic Regression was more effective at capturing fraudulent transactions at the cost of more false-positive predictions.



Overall, the project demonstrates how data-driven techniques can help identify suspicious transaction patterns and support better financial fraud monitoring.



\## Author



\*\*Pallavi Bhad\*\*



\- GitHub: \[@PallaviBhad](https://github.com/PallaviBhad)

\- GitHub Profile: https://github.com/PallaviBhad


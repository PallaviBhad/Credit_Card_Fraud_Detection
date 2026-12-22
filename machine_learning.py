
import pandas as pd
import numpy as np

import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline

from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report,
    average_precision_score,
    roc_auc_score
)

# ==========================================
# STEP 1: LOAD DATA
# ==========================================

print("Loading credit card dataset...")

df = pd.read_csv("data/creditcard.csv")

print("Dataset shape:", df.shape)

print("\nClass distribution:")
print(df["Class"].value_counts())

# ==========================================
# STEP 2: PREPARE FEATURES
# ==========================================

X = df.drop("Class", axis=1)
y = df["Class"]

# Split before training to prevent data leakage
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("\nTraining records:", len(X_train))
print("Testing records:", len(X_test))

# ==========================================
# STEP 3: LOGISTIC REGRESSION
# ==========================================

print("\nTraining Logistic Regression...")

logistic_model = Pipeline([
    ("scaler", StandardScaler()),
    ("model", LogisticRegression(
        class_weight="balanced",
        max_iter=2000,
        random_state=42
    ))
])

logistic_model.fit(X_train, y_train)

logistic_predictions = logistic_model.predict(X_test)
logistic_probabilities = logistic_model.predict_proba(X_test)[:, 1]

# ==========================================
# STEP 4: RANDOM FOREST
# ==========================================

print("\nTraining Random Forest...")

random_forest_model = RandomForestClassifier(
    n_estimators=300,
    max_depth=12,
    min_samples_leaf=2,
    class_weight="balanced_subsample",
    random_state=42,
    n_jobs=-1
)

random_forest_model.fit(X_train, y_train)

rf_predictions = random_forest_model.predict(X_test)
rf_probabilities = random_forest_model.predict_proba(X_test)[:, 1]

# ==========================================
# STEP 5: EVALUATE MODELS
# ==========================================

def evaluate_model(name, actual, predicted, probabilities):

    print("\n================================")
    print(name)
    print("================================")

    precision = precision_score(
        actual, predicted, zero_division=0
    )

    recall = recall_score(
        actual, predicted, zero_division=0
    )

    f1 = f1_score(
        actual, predicted, zero_division=0
    )

    accuracy = accuracy_score(actual, predicted)

    pr_auc = average_precision_score(
        actual, probabilities
    )

    roc_auc = roc_auc_score(
        actual, probabilities
    )

    cm = confusion_matrix(actual, predicted)

    print(f"Accuracy:  {accuracy * 100:.2f}%")
    print(f"Precision: {precision * 100:.2f}%")
    print(f"Recall:    {recall * 100:.2f}%")
    print(f"F1 Score:  {f1 * 100:.2f}%")
    print(f"PR-AUC:    {pr_auc:.4f}")
    print(f"ROC-AUC:   {roc_auc:.4f}")

    print("\nConfusion Matrix:")
    print(cm)

    print("\nClassification Report:")
    print(classification_report(
        actual,
        predicted,
        zero_division=0
    ))

    return {
        "Model": name,
        "Accuracy": accuracy,
        "Precision": precision,
        "Recall": recall,
        "F1 Score": f1,
        "PR-AUC": pr_auc,
        "ROC-AUC": roc_auc
    }


# ==========================================
# STEP 6: COMPARE BOTH MODELS
# ==========================================

logistic_results = evaluate_model(
    "Logistic Regression",
    y_test,
    logistic_predictions,
    logistic_probabilities
)

rf_results = evaluate_model(
    "Random Forest",
    y_test,
    rf_predictions,
    rf_probabilities
)

comparison = pd.DataFrame([
    logistic_results,
    rf_results
])

print("\n================================")
print("MODEL PERFORMANCE COMPARISON")
print("================================")

print(comparison.to_string(index=False))

comparison.to_csv(
    "outputs/machine_learning_comparison.csv",
    index=False
)

# ==========================================
# STEP 7: CONFUSION MATRIX VISUALIZATION
# ==========================================

fig, axes = plt.subplots(1, 2, figsize=(12, 5))

models = [
    ("Logistic Regression", logistic_predictions),
    ("Random Forest", rf_predictions)
]

for ax, (name, predictions) in zip(axes, models):

    cm = confusion_matrix(y_test, predictions)

    sns.heatmap(
        cm,
        annot=True,
        fmt=",d",
        cmap="Blues",
        xticklabels=["Normal", "Fraud"],
        yticklabels=["Normal", "Fraud"],
        ax=ax
    )

    ax.set_title(name)
    ax.set_xlabel("Predicted")
    ax.set_ylabel("Actual")

plt.tight_layout()

plt.savefig(
    "outputs/05_ml_confusion_matrices.png",
    dpi=300
)

plt.show()

# ==========================================
# STEP 8: PRECISION AND RECALL COMPARISON
# ==========================================

comparison_plot = comparison.set_index("Model")[
    ["Precision", "Recall", "F1 Score"]
]

comparison_plot.plot(
    kind="bar",
    figsize=(10, 6)
)

plt.title("Machine Learning Model Comparison")
plt.ylabel("Score")
plt.ylim(0, 1)
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig(
    "outputs/06_ml_model_comparison.png",
    dpi=300
)

plt.show()

print("\nMachine learning evaluation completed!")
print("Check the outputs folder for charts and results.")

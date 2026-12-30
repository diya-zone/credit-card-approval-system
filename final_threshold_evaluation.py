import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    average_precision_score
)

# Load dataset
data = pd.read_csv("data/cleaned_credit_dataset.csv")

numerical_features = [
    "CNT_CHILDREN",
    "AMT_INCOME_TOTAL",
    "DAYS_BIRTH",
    "DAYS_EMPLOYED",
    "CNT_FAM_MEMBERS"
]

categorical_features = [
    "FLAG_OWN_CAR",
    "FLAG_OWN_REALTY",
    "NAME_INCOME_TYPE",
    "NAME_EDUCATION_TYPE",
    "NAME_FAMILY_STATUS",
    "NAME_HOUSING_TYPE",
    "OCCUPATION_TYPE"
]

X = data[numerical_features + categorical_features]
y = data["CREDIT_RISK"]

# Same train/test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.20,
    random_state=42, stratify=y
)

# Load Random Forest model
model = joblib.load("credit_risk_model.pkl")

# Predict probabilities
probabilities = model.predict_proba(X_test)[:, 1]

print("\nRANDOM FOREST THRESHOLD EVALUATION")
print("=" * 65)

for threshold in [0.30, 0.35, 0.40, 0.45, 0.50, 0.55, 0.60]:

    predictions = (probabilities >= threshold).astype(int)

    precision = precision_score(
        y_test, predictions, zero_division=0
    )

    recall = recall_score(
        y_test, predictions, zero_division=0
    )

    f1 = f1_score(
        y_test, predictions, zero_division=0
    )

    cm = confusion_matrix(y_test, predictions)

    print(f"\nThreshold: {threshold}")
    print(f"Precision: {precision:.3f}")
    print(f"Recall:    {recall:.3f}")
    print(f"F1-score:  {f1:.3f}")
    print(f"False positives: {cm[0][1]}")
    print(f"False negatives: {cm[1][0]}")

print("\nPR-AUC:", average_precision_score(y_test, probabilities))
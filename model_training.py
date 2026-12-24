# Credit Card Approval Prediction System

import pandas as pd
import joblib
import shap
import matplotlib.pyplot as plt

from sklearn.model_selection import (
    train_test_split,
    StratifiedKFold,
    cross_validate
)

# Machine Learning Algorithms
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier

from sklearn.pipeline import Pipeline

# Model Evaluation Metrics
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    classification_report,
    roc_auc_score,
    precision_score,
    recall_score,
    f1_score
)

from data_preprocessing import create_preprocessor


# Function 1: Load and prepare training data

def load_training_data(file_path):

    column_names = [
        "A1", "A2", "A3", "A4", "A5",
        "A6", "A7", "A8", "A9", "A10",
        "A11", "A12", "A13", "A14", "A15",
        "A16"
    ]

    data = pd.read_csv(
        file_path,
        header=None,
        names=column_names,
        na_values="?"
    )

    X = data.drop("A16", axis=1)

    y = data["A16"].map({
        "+": 1,
        "-": 0
    })

    return X, y


# Function 2: Split data into training and testing sets

def split_training_data(X, y):

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )

    return X_train, X_test, y_train, y_test


# Function 3: Train the machine learning model

def train_model(X_train, y_train):

    model = Pipeline([
        ("preprocessor", create_preprocessor()),
        ("classifier", LogisticRegression(max_iter=1000))
    ])

    model.fit(X_train, y_train)

    return model


# Function 4: Evaluate the trained model

def evaluate_model(model, X_test, y_test):

    y_pred = model.predict(X_test)

    accuracy = accuracy_score(y_test, y_pred)

    matrix = confusion_matrix(y_test, y_pred)

    # Extract values from confusion matrix
    tn, fp, fn, tp = matrix.ravel()

    # Display confusion matrix details
    print("\n===== CONFUSION MATRIX DETAILS =====")
    print("True Negative:", tn)
    print("False Positive:", fp)
    print("False Negative:", fn)
    print("True Positive:", tp)

    report = classification_report(y_test, y_pred)

    probabilities = model.predict_proba(X_test)[:, 1]

    auc = roc_auc_score(y_test, probabilities)

    print("===== MODEL EVALUATION =====")
    print("Accuracy:", accuracy)

    print("Confusion Matrix:")
    print(matrix)

    print("Classification Report:")
    print(report)

    print("ROC-AUC Score:", auc)


# Function 5: Complete model training workflow

def run_training_workflow(file_path):

    X, y = load_training_data(file_path)

    X_train, X_test, y_train, y_test = split_training_data(X, y)

    model = train_model(X_train, y_train)

    evaluate_model(model, X_test, y_test)

    return model


# Function 6: Save the trained model

def save_model(model, file_path):

    joblib.dump(model, file_path)

    print("Model saved successfully!")


# Function 7: Load the saved model

def load_saved_model(file_path):

    model = joblib.load(file_path)

    print("Model loaded successfully!")

    return model


# Function 8: Compare different machine learning models

def compare_models(X_train, X_test, y_train, y_test):

    models = {
        "Logistic Regression": LogisticRegression(max_iter=1000),

        "Decision Tree": DecisionTreeClassifier(
            random_state=42
        ),

        "Random Forest": RandomForestClassifier(
            n_estimators=100,
            random_state=42
        )
    }

    results = []

    for model_name, algorithm in models.items():

        model = Pipeline([
            ("preprocessor", create_preprocessor()),
            ("classifier", algorithm)
        ])

        model.fit(X_train, y_train)

        y_train_pred = model.predict(X_train)

        y_pred = model.predict(X_test)

        train_accuracy = accuracy_score(
            y_train,
            y_train_pred
        )

        accuracy = accuracy_score(y_test, y_pred)

        probabilities = model.predict_proba(X_test)[:, 1]

        precision = precision_score(y_test, y_pred)

        recall = recall_score(y_test, y_pred)

        f1 = f1_score(y_test, y_pred)

        auc = roc_auc_score(y_test, probabilities)

        results.append({
            "Model": model_name,
            "Training Accuracy": train_accuracy,
            "Testing Accuracy": accuracy,
            "Precision": precision,
            "Recall": recall,
            "F1 Score": f1,
            "ROC-AUC": auc
        })

    results_df = pd.DataFrame(results)

    print("\n===== MODEL COMPARISON =====")

    print(results_df.to_string(index=False))

    return results_df


# Function 9: Perform 5-Fold Cross-Validation

def cross_validate_models(X, y):

    models = {
        "Logistic Regression": LogisticRegression(max_iter=1000),

        "Decision Tree": DecisionTreeClassifier(
            random_state=42
        ),

        "Random Forest": RandomForestClassifier(
            n_estimators=100,
            random_state=42
        )
    }

    cv = StratifiedKFold(
        n_splits=5,
        shuffle=True,
        random_state=42
    )

    # Define evaluation metrics

    scoring = {
        "accuracy": "accuracy",
        "precision": "precision",
        "recall": "recall",
        "f1": "f1",
        "roc_auc": "roc_auc"
    }

    results = []

    for model_name, classifier in models.items():

        pipeline = Pipeline([
            ("preprocessor", create_preprocessor()),
            ("classifier", classifier)
        ])

        # Perform cross-validation

        scores = cross_validate(
            pipeline,
            X,
            y,
            cv=cv,
            scoring=scoring
        )

        # Store evaluation results

        results.append({
            "Model": model_name,

            "Mean Accuracy": scores["test_accuracy"].mean(),

            "Precision": scores["test_precision"].mean(),

            "Recall": scores["test_recall"].mean(),

            "F1 Score": scores["test_f1"].mean(),

            "ROC-AUC": scores["test_roc_auc"].mean(),

            "Standard Deviation": scores["test_accuracy"].std()
        })

    results_df = pd.DataFrame(results)

    print("\n===== 5-FOLD CROSS-VALIDATION RESULTS =====")

    print(results_df.to_string(index=False))

    return results_df
# Function 10: Analyse Random Forest Feature Importance

def analyze_feature_importance(X_train, y_train):

    # Create Random Forest model

    model = Pipeline([
        ("preprocessor", create_preprocessor()),
        ("classifier", RandomForestClassifier(
            n_estimators=100,
            random_state=42
        ))
    ])

    # Train the model

    model.fit(X_train, y_train)

    # Extract trained preprocessor

    preprocessor = model.named_steps["preprocessor"]

    # Extract feature names after preprocessing

    feature_names = preprocessor.get_feature_names_out()

    # Extract feature importance values

    importance_values = model.named_steps[
        "classifier"
    ].feature_importances_

    # Create feature importance DataFrame

    importance_df = pd.DataFrame({
        "Feature": feature_names,
        "Importance": importance_values
    })

    # Sort features by importance

    importance_df = importance_df.sort_values(
        by="Importance",
        ascending=False
    )

    # Display results

    print("\n===== RANDOM FOREST FEATURE IMPORTANCE =====")

    print(importance_df.to_string(index=False))

    return importance_df
# Function 11: Visualize Feature Importance

def visualize_feature_importance(importance_df):

    import matplotlib.pyplot as plt

    # Select the top 10 important features
    top_features = importance_df.head(10)

    # Reverse the order for horizontal bar chart
    top_features = top_features.sort_values(
        by="Importance",
        ascending=True
    )

    # Create the bar chart
    plt.figure(figsize=(10, 6))

    plt.barh(
        top_features["Feature"],
        top_features["Importance"]
    )

    # Add chart title and labels
    plt.title("Top 10 Random Forest Feature Importances")
    plt.xlabel("Importance Score")
    plt.ylabel("Features")

    # Display the chart
    plt.tight_layout()
    plt.savefig(
    "feature_importance.png",
    dpi=300,
    bbox_inches="tight"
    )
    plt.show()

# Function 12: Explain Random Forest Predictions using SHAP

def explain_predictions_with_shap(X_train, y_train, X_test,applicant_index=0):
    # Validate applicant index
    if not isinstance(applicant_index, int):
        raise TypeError("Applicant index must be an integer.")

    if applicant_index < 0 or applicant_index >= len(X_test):
        raise IndexError("Applicant index is out of range.")
    
    # Create Random Forest model
    model = Pipeline([
        ("preprocessor", create_preprocessor()),
        ("classifier", RandomForestClassifier(
            n_estimators=100,
            random_state=42
        ))
    ])

    # Train the model
    model.fit(X_train, y_train)

    # Transform test data
    preprocessor = model.named_steps["preprocessor"]
    X_test_transformed = preprocessor.transform(X_test)

    # Create SHAP explainer
    explainer = shap.TreeExplainer(
        model.named_steps["classifier"]
    )

    # Calculate SHAP values
    shap_values = explainer.shap_values(
        X_test_transformed
    )

    # Get transformed feature names
    feature_names = preprocessor.get_feature_names_out()
        # Extract SHAP values for Approved class
    approved_shap_values = shap_values[:, :, 1]

    # Get SHAP values for the selected applicant
    applicant_shap_values = approved_shap_values[applicant_index]

    # Create a DataFrame for individual SHAP values
    applicant_importance = pd.DataFrame({
        "Feature": feature_names,
        "SHAP Value": applicant_shap_values
    })

    # Sort features by absolute SHAP value
    applicant_importance["Absolute SHAP"] = applicant_importance["SHAP Value"].abs()

    applicant_importance = applicant_importance.sort_values(
        by="Absolute SHAP",
        ascending=False
    )

    # Display top 10 contributing features
    print("\n===== INDIVIDUAL APPLICANT EXPLANATION =====")
    print(f"Applicant Index: {applicant_index}")
    print("\nTop 10 contributing features:")
    print(applicant_importance[["Feature", "SHAP Value"]].head(10).to_string(index=False))

    print("SHAP values calculated successfully!")
    print("Approved class SHAP shape:", approved_shap_values.shape)

    # Create and save SHAP summary plot
    shap.summary_plot(
        approved_shap_values,
        X_test_transformed,
        feature_names=feature_names,
        show=False
    )

    # Save SHAP visualization
    plt.savefig(
        "shap_summary.png",
        dpi=300,
        bbox_inches="tight"
    )

    # Display summary plot
    plt.show()
    plt.close()

    print("SHAP summary plot saved successfully!")

    # Get SHAP base value for Approved class
    base_value = explainer.expected_value[1]

    # Create individual SHAP explanation
    individual_explanation = shap.Explanation(
        values=approved_shap_values[applicant_index],
        base_values=base_value,
        data=X_test_transformed[applicant_index],
        feature_names=feature_names
    )

        # Generate individual waterfall plot
    shap.plots.waterfall(
        individual_explanation,
        max_display=10,
        show=False
    )

    # Save waterfall visualization
    plt.savefig(
        "shap_waterfall.png",
        dpi=300,
        bbox_inches="tight"
    )

    # Display waterfall plot
    plt.show()
    plt.close()

    print("SHAP waterfall plot saved successfully!")

    return shap_values
# Function 13: Analyze Prediction Thresholds

def analyze_prediction_thresholds(model, X_test, y_test):

    # Get approval probabilities
    probabilities = model.predict_proba(X_test)[:, 1]

    # Define different thresholds
    thresholds = [0.3, 0.4, 0.5, 0.6, 0.7]

    print("\n===== PREDICTION THRESHOLD ANALYSIS =====")

    for threshold in thresholds:

        # Generate predictions using threshold
        predictions = (probabilities >= threshold).astype(int)

        # Calculate evaluation metrics
        precision = precision_score(y_test, predictions)
        recall = recall_score(y_test, predictions)
        f1 = f1_score(y_test, predictions)

        print(f"\nThreshold: {threshold}")
        print("Precision:", round(precision, 3))
        print("Recall:", round(recall, 3))
        print("F1 Score:", round(f1, 3))
# Function 14: Visualize Threshold Performance

def visualize_threshold_performance(model, X_test, y_test):

    # Get approval probabilities
    probabilities = model.predict_proba(X_test)[:, 1]

    # Define thresholds
    thresholds = [0.3, 0.4, 0.5, 0.6, 0.7]

    # Create empty lists
    precision_values = []
    recall_values = []
    f1_values = []

    # Calculate metrics for each threshold
    for threshold in thresholds:

        predictions = (probabilities >= threshold).astype(int)

        precision_values.append(precision_score(y_test, predictions))
        recall_values.append(recall_score(y_test, predictions))
        f1_values.append(f1_score(y_test, predictions))

    # Create line graph
    plt.figure(figsize=(10, 6))

    plt.plot(thresholds, precision_values, marker="o", label="Precision")
    plt.plot(thresholds, recall_values, marker="o", label="Recall")
    plt.plot(thresholds, f1_values, marker="o", label="F1 Score")

    plt.xlabel("Prediction Threshold")
    plt.ylabel("Performance Score")
    plt.title("Model Performance at Different Thresholds")

    plt.legend()
    plt.grid(True)

    # Save graph
    plt.savefig("threshold_performance.png", dpi=300)

    print("Threshold performance graph saved successfully!")

    plt.show()
    plt.close()
# Main execution

if __name__ == "__main__":

    dataset_path = "data/crx.data"

    # Train the model

    trained_model = run_training_workflow(dataset_path)

    # Save the trained model

    save_model(trained_model, "credit_approval_model.pkl")
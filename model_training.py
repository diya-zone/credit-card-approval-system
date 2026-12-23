# Credit Card Approval Prediction System

import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report, roc_auc_score

from data_preprocessing import create_preprocessor
# Function 1: Load and prepare training data

def load_training_data(file_path):

    # Define column names
    column_names = [
        "A1", "A2", "A3", "A4", "A5",
        "A6", "A7", "A8", "A9", "A10",
        "A11", "A12", "A13", "A14", "A15",
        "A16"
    ]

    # Load dataset
    data = pd.read_csv(
        file_path,
        header=None,
        names=column_names,
        na_values="?"
    )

    # Separate input features
    X = data.drop("A16", axis=1)

    # Separate target column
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

    # Create machine learning pipeline
    model = Pipeline([
        ("preprocessor", create_preprocessor()),
        ("classifier", LogisticRegression(max_iter=1000))
    ])

    # Train the model
    model.fit(X_train, y_train)

    return model
# Function 4: Evaluate the trained model

def evaluate_model(model, X_test, y_test):

    # Predict approval decisions
    y_pred = model.predict(X_test)

    # Calculate accuracy
    accuracy = accuracy_score(y_test, y_pred)

    # Calculate confusion matrix
    matrix = confusion_matrix(y_test, y_pred)

    # Generate classification report
    report = classification_report(y_test, y_pred)

    # Calculate ROC-AUC score
    probabilities = model.predict_proba(X_test)[:, 1]
    auc = roc_auc_score(y_test, probabilities)

    # Display evaluation results
    print("===== MODEL EVALUATION =====")
    print("Accuracy:", accuracy)
    print("Confusion Matrix:")
    print(matrix)
    print("Classification Report:")
    print(report)
    print("ROC-AUC Score:", auc)
# Function 5: Complete model training workflow

def run_training_workflow(file_path):

    # Step 1: Load dataset
    X, y = load_training_data(file_path)

    # Step 2: Split dataset
    X_train, X_test, y_train, y_test = split_training_data(X, y)

    # Step 3: Train model
    model = train_model(X_train, y_train)

    # Step 4: Evaluate model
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

# Main execution

if __name__ == "__main__":

    dataset_path = "data/crx.data"

    # Train the model
    trained_model = run_training_workflow(dataset_path)

    # Save the trained model
    save_model(trained_model, "credit_approval_model.pkl")
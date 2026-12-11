# Credit Card Approval Prediction System

import csv
import statistics
import pandas as pd

from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler


# Function 1: Load the credit approval dataset
def load_dataset(file_path):

    with open(file_path, "r", newline="") as file:
        reader = csv.reader(file)
        rows = list(reader)

    return rows


# Function 2: Count missing values in each column
def count_missing_values(rows):

    missing_counts = []

    for col in range(len(rows[0])):
        count = sum(1 for row in rows if row[col] == "?")
        missing_counts.append(count)

    return missing_counts

# Function 3: Find the mode of a column
def calculate_mode(rows, column_index):

    values = [
        row[column_index]
        for row in rows
        if row[column_index] != "?"
    ]

    mode_value = max(set(values), key=values.count)

    return mode_value    
# Function 4: Fill missing categorical values using mode
def fill_categorical_missing_values(rows, categorical_columns):

    for col in categorical_columns:

        mode_value = calculate_mode(rows, col)

        for row in rows:

            if row[col] == "?":
                row[col] = mode_value

    return rows
# Function 5: Fill missing numerical values using median
def fill_numerical_missing_values(rows, numerical_columns):

    for col in numerical_columns:

        values = [
            float(row[col])
            for row in rows
            if row[col] != "?"
        ]

        median_value = statistics.median(values)

        for row in rows:

            if row[col] == "?":
                row[col] = str(median_value)

    return rows
# Function 6: Complete data preprocessing workflow
def preprocess_dataset(file_path):

    # Step 1: Load the original dataset
    rows = load_dataset(file_path)

    # Step 2: Create a separate copy
    cleaned_rows = [row.copy() for row in rows]

    # Step 3: Identify categorical and numerical columns
    categorical_columns = [0, 3, 4, 5, 6, 8, 9, 11, 12]
    numerical_columns = [1, 2, 7, 10, 13, 14]

    # Step 4: Fill missing categorical values
    cleaned_rows = fill_categorical_missing_values(
        cleaned_rows, categorical_columns
    )

    # Step 5: Fill missing numerical values
    cleaned_rows = fill_numerical_missing_values(
        cleaned_rows, numerical_columns
    )

    return cleaned_rows
# Function 7: Create machine learning preprocessing pipeline
def create_preprocessor():

    # Identify numerical and categorical columns
    numerical_columns = ["A2", "A3", "A8", "A11", "A14", "A15"]

    categorical_columns = [
        "A1", "A4", "A5", "A6", "A7",
        "A9", "A10", "A12", "A13"
    ]

    # Numerical preprocessing
    numerical_pipeline = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler())
    ])

    # Categorical preprocessing
    categorical_pipeline = Pipeline([
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("encoder", OneHotEncoder(handle_unknown="ignore"))
    ])

    # Combine both pipelines
    preprocessor = ColumnTransformer(
        transformers=[
            ("num", numerical_pipeline, numerical_columns),
            ("cat", categorical_pipeline, categorical_columns)
        ]
    )

    return preprocessor
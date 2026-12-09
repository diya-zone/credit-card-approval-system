# Credit Card Approval Prediction System

import csv
import statistics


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
# Credit Card Approval Prediction System

import csv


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
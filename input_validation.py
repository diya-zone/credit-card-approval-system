# Credit Card Approval Prediction System

import pandas as pd

# Numerical features
NUMERICAL_FEATURES = [
    "A2", "A3", "A8", "A11", "A14", "A15"
]

# Categorical features
CATEGORICAL_FEATURES = [
    "A1", "A4", "A5", "A6", "A7",
    "A9", "A10", "A12", "A13"
]

# All model input features
MODEL_FEATURES = [
    "A1", "A2", "A3", "A4", "A5",
    "A6", "A7", "A8", "A9", "A10",
    "A11", "A12", "A13", "A14", "A15"
]
# Valid categorical values
VALID_CATEGORIES = {
    "A1": ["a", "b"],
    "A4": ["l", "u", "y"],
    "A5": ["g", "gg", "p"],
    "A6": [
        "aa", "c", "cc", "d", "e", "ff", "i",
        "j", "k", "m", "q", "r", "w", "x"
    ],
    "A7": ["bb", "dd", "ff", "h", "j", "n", "o", "v", "z"],
    "A9": ["f", "t"],
    "A10": ["f", "t"],
    "A12": ["f", "t"],
    "A13": ["g", "p", "s"]
}
def validate_categorical_features(applicant_data):

    errors = []

    for feature, valid_values in VALID_CATEGORIES.items():

        value = applicant_data.get(feature)

        if value is None or pd.isna(value):
            continue

        value = str(value).strip().lower()

        if value not in valid_values:
            errors.append(
                f"Invalid value for {feature}: {value}. "
                f"Accepted values: {valid_values}"
            )
        else:
            applicant_data[feature] = value

    return errors
def validate_numerical_features(applicant_data):

    errors = []

    for feature in NUMERICAL_FEATURES:

        value = applicant_data.get(feature)

        # Allow missing values because the ML pipeline handles them
        if value is None or pd.isna(value):
            continue

        try:
            numeric_value = float(value)

            if not pd.notna(numeric_value) or numeric_value in (float("inf"), float("-inf")):
                raise ValueError

            applicant_data[feature] = numeric_value

        except (ValueError, TypeError):
            errors.append(
                f"Invalid numerical value for {feature}: {value}"
            )

    return errors
def validate_applicant_input(applicant_data):

    errors = []

    # Check whether all 15 features are present
    missing_features = [
        feature for feature in MODEL_FEATURES
        if feature not in applicant_data
    ]

    if missing_features:
        errors.append(
            f"Missing features: {missing_features}"
        )

    # Validate categorical features
    errors.extend(
        validate_categorical_features(applicant_data)
    )

    # Validate numerical features
    errors.extend(
        validate_numerical_features(applicant_data)
    )

    return errors
def prepare_applicant_dataframe(applicant_data):

    # Arrange features in the correct order
    ordered_data = {
        feature: applicant_data.get(feature)
        for feature in MODEL_FEATURES
    }

    # Convert dictionary into DataFrame
    applicant_df = pd.DataFrame([ordered_data])

    return applicant_df
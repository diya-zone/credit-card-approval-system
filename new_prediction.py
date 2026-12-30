import joblib
import pandas as pd

from model_config import MODEL_PATH, PREDICTION_THRESHOLD


# Load trained model
model = joblib.load(MODEL_PATH)


def predict_credit_risk(applicant_data):

    # Convert user-friendly inputs into training format
    data = {
        "CNT_CHILDREN": applicant_data["children"],
        "AMT_INCOME_TOTAL": applicant_data["annual_income"],
        "DAYS_BIRTH": -applicant_data["age"] * 365,
        "DAYS_EMPLOYED": -applicant_data["employment_years"] * 365,
        "CNT_FAM_MEMBERS": applicant_data["family_members"],

        "FLAG_OWN_CAR": applicant_data["car"],
        "FLAG_OWN_REALTY": applicant_data["property"],
        "NAME_INCOME_TYPE": applicant_data["income_type"],
        "NAME_EDUCATION_TYPE": applicant_data["education"],
        "NAME_FAMILY_STATUS": applicant_data["family_status"],
        "NAME_HOUSING_TYPE": applicant_data["housing"],
        "OCCUPATION_TYPE": applicant_data["occupation"]
    }

    # Prepare input
    applicant_df = pd.DataFrame([data])

    # Predict probability
    probability = model.predict_proba(applicant_df)[0][1]

    # Apply threshold
    prediction = int(probability >= PREDICTION_THRESHOLD)

    return {
        "risk_category": "HIGH RISK" if prediction == 1 else "LOW RISK",
        "high_risk_probability": round(float(probability) * 100, 2),
        "threshold": PREDICTION_THRESHOLD,
        "model": "Random Forest"
    }
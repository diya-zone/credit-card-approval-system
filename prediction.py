# Credit Card Approval Prediction System

from model_training import load_saved_model


# Function 1: Load the trained model

def load_prediction_model():

    model = load_saved_model("credit_approval_model.pkl")

    return model
# Function 2: Predict credit card approval

def predict_approval(model, applicant_data):

    # Predict approval decision
    prediction = model.predict(applicant_data)

    # Calculate approval probability
    probability = model.predict_proba(applicant_data)

    # Extract approval probability
    approval_probability = probability[0][1]

    # Convert numerical prediction into a decision
    if prediction[0] == 1:
        decision = "APPROVED"
    else:
        decision = "REJECTED"

    return decision, approval_probability
# Function 3: Classify applicant risk

def classify_risk(approval_probability):

    if approval_probability >= 0.70:

        risk_level = "LOW"

    elif approval_probability >= 0.40:

        risk_level = "MEDIUM"

    else:

        risk_level = "HIGH"

    return risk_level
# Function 4: Complete prediction workflow

def predict_applicant(applicant_data):

    # Step 1: Load trained model
    model = load_prediction_model()

    # Step 2: Predict approval decision
    decision, probability = predict_approval(
        model, applicant_data
    )

    # Step 3: Classify risk
    risk_level = classify_risk(probability)

    # Step 4: Return all results
    return decision, probability, risk_level
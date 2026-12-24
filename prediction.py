# Credit Card Approval Prediction System

from model_training import load_saved_model
import database

from input_validation import (
    validate_applicant_input,
    prepare_applicant_dataframe
)

# Function 1: Load the trained model

def load_prediction_model():

    try:
        model = load_saved_model("credit_approval_model.pkl")
        return model

    except FileNotFoundError:
        print("ERROR: Trained model file not found.")
        return None

    except Exception as error:
        print("ERROR: Unable to load the prediction model.")
        print("Details:", error)
        return None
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
# Function 5: Complete applicant prediction and database workflow

def process_applicant_prediction(applicant_id, applicant_data):

    # Step 1: Check whether applicant exists
    if not database.applicant_exists(applicant_id):
        return {
            "status": "FAILED",
            "errors": [f"Applicant ID {applicant_id} does not exist."]
        }

    # Step 2: Validate applicant input
    errors = validate_applicant_input(applicant_data)

    if errors:
        return {
            "status": "FAILED",
            "errors": errors
        }

    # Step 3: Prepare applicant DataFrame
    applicant_df = prepare_applicant_dataframe(applicant_data)
    
    # Step 4: Generate prediction
    decision, probability, risk_level = predict_applicant(
        applicant_df
    )

    # Step 5: Save prediction in database
    database.insert_prediction(
        applicant_id,
        decision,
        float(probability),
        risk_level
    )
    # Step 6: Return prediction result
    return {
        "status": "SUCCESS",
        "applicant_id": applicant_id,
        "decision": decision,
        "approval_probability": float(probability),
        "risk_level": risk_level
    }
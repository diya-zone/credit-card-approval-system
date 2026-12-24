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

    try:
        prediction = model.predict(applicant_data)
        probability = model.predict_proba(applicant_data)

        approval_probability = probability[0][1]

        if prediction[0] == 1:
            decision = "APPROVED"
        else:
            decision = "REJECTED"

        return decision, approval_probability

    except Exception as error:
        print("ERROR: Unable to generate prediction.")
        print("Details:", error)
        return None, None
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

    model = load_prediction_model()

    if model is None:
        return None, None, None

    decision, probability = predict_approval(model, applicant_data)

    if decision is None or probability is None:
        return None, None, None

    risk_level = classify_risk(probability)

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
    # Check whether prediction was successful
    if decision is None or probability is None or risk_level is None:
        return {
            "status": "FAILED",
            "errors": ["Unable to generate prediction. Please try again."]
        }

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
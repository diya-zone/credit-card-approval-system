import database
from fastapi import FastAPI, HTTPException
from prediction import process_applicant_prediction

# Create FastAPI application
app = FastAPI(
    title="Credit Card Approval Prediction System",
    description="API for predicting credit card approval",
    version="1.0.0"
)

# Home route
@app.get("/")
def home():
    return {
        "message": "Welcome to Credit Card Approval Prediction System!",
        "status": "API is running successfully"
    }
@app.get("/applicants")
def get_applicants():
    applicants = database.get_all_applicants()

    return {
        "total_applicants": len(applicants),
        "applicants": applicants
    }
@app.post("/predict")
def predict_applicant_api(applicant_id: int, applicant_data: dict):

    result = process_applicant_prediction(
        applicant_id,
        applicant_data
    )

    return result
@app.get("/applicants/{applicant_id}/predictions")
def get_prediction_history(applicant_id: int):

    # Check whether applicant exists
    applicant = database.get_applicant_by_id(applicant_id)

    if applicant is None:
        raise HTTPException(
            status_code=404,
            detail="Applicant not found"
        )

    # Retrieve prediction history
    predictions = database.get_applicant_predictions(applicant_id)

    return {
        "applicant_id": applicant_id,
        "total_predictions": len(predictions),
        "predictions": predictions
    }
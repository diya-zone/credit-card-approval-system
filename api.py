import database
from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI, HTTPException
from prediction import process_applicant_prediction
from new_prediction import predict_credit_risk
# Create FastAPI application
app = FastAPI(
    title="Credit Card Approval Prediction System",
    description="API for predicting credit card approval",
    version="1.0.0"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500",
        "http://127.0.0.1:5501",
        "http://localhost:5501"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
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
# Get individual applicant details
@app.get("/applicants/{applicant_id}")
def get_applicant_details(applicant_id: int):

    applicant = database.get_applicant_by_id(applicant_id)

    # Check whether applicant exists
    if applicant is None:
        raise HTTPException(
            status_code=404,
            detail="Applicant not found"
        )

    return {
        "applicant_id": applicant[0],
        "applicant_name": applicant[1],
        "age": applicant[2],
        "annual_income": applicant[3],
        "employment_status": applicant[4],
        "debt": applicant[5]
    }
# Get applicant prediction summary
@app.get("/applicants/{applicant_id}/prediction-summary")
def get_prediction_summary(applicant_id: int):

    # Check whether applicant exists
    applicant = database.get_applicant_by_id(applicant_id)

    if applicant is None:
        raise HTTPException(
            status_code=404,
            detail="Applicant not found"
        )

    summary = database.get_applicant_prediction_summary(applicant_id)

    return {
        "applicant_id": applicant_id,
        "total_predictions": summary[0],
        "approved_predictions": summary[1],
        "rejected_predictions": summary[2]
    }
# Get overall prediction statistics
@app.get("/statistics")
def get_overall_statistics():

    statistics = database.get_overall_prediction_statistics()

    return {
        "total_applicants": statistics[0],
        "total_predictions": statistics[1],
        "approved_predictions": statistics[2],
        "rejected_predictions": statistics[3],
        "average_approval_probability": statistics[4]
    }
# New credit risk assessment endpoint
@app.post("/risk-assessment")
def risk_assessment(applicant_data: dict):

    try:
        result = predict_credit_risk(applicant_data)

        return {
            "message": "Credit risk assessment completed successfully",
            "result": result
        }

    except KeyError as error:
        raise HTTPException(
            status_code=400,
            detail=f"Missing applicant field: {error}"
        )

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )
import database
from fastapi import FastAPI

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
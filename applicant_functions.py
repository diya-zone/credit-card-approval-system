# Credit Card Approval Prediction System
import math

# Function 1: Calculate monthly income
def calculate_monthly_income(annual_income):
    monthly_income = annual_income / 12
    return monthly_income


# Function 2: Check applicant details
def check_applicant_details(applicant):

    required_fields = [
        "name",
        "age",
        "annual_income",
        "employment",
        "existing_debt"
    ]

    # Check whether all required fields exist
    for field in required_fields:
        if field not in applicant or applicant[field] is None:
            return False

    # Check empty name
    if applicant["name"].strip() == "":
        return False

    # Check valid age
    if applicant["age"] < 18 or applicant["age"] > 100:
        return False

    # Check valid annual income
    if not math.isfinite(applicant["annual_income"]) or applicant["annual_income"] <= 0:
       return False

    # Check valid existing debt
    if not math.isfinite(applicant["existing_debt"]) or applicant["existing_debt"] < 0:
       return False

    # Check employment status
    valid_employment_types = [
        "salaried",
        "self-employed",
        "unemployed",
        "student",
        "retired"
    ]

    if applicant["employment"].strip().lower() not in valid_employment_types:
        return False

    return True


# Function 3: Display applicant information
def display_applicant_details(applicant):

    print("===== APPLICANT DETAILS =====")

    print("Name:", applicant["name"])
    print("Age:", applicant["age"])
    print("Annual Income:", applicant["annual_income"])

    monthly_income = calculate_monthly_income(
        applicant["annual_income"]
    )

    print("Monthly Income:", monthly_income)
    print("Employment:", applicant["employment"])
    print("Existing Debt:", applicant["existing_debt"])


# Function 4: Get valid integer input
def get_valid_integer(prompt):

    while True:
        try:
            value = int(input(prompt))
            return value

        except ValueError:
            print("Invalid input! Please enter a whole number.")


# Function 5: Get valid decimal input
def get_valid_float(prompt):

    while True:
        try:
            value = float(input(prompt))

            if not math.isfinite(value):
                print("Invalid input! Please enter a finite number.")
                continue

            return value

        except ValueError:
            print("Invalid input! Please enter a valid number.")
# Credit Card Approval Prediction System

# Function 1: Calculate monthly income
def calculate_monthly_income(annual_income):
    monthly_income = annual_income / 12
    return monthly_income


# Function 2: Check applicant information
def check_applicant_details(applicant):
    required_fields = [
        "name",
        "age",
        "annual_income",
        "employment",
        "existing_debt"
    ]

    for field in required_fields:
        if field not in applicant or applicant[field] is None:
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
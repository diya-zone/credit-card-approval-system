# Credit Card Approval Prediction System

# Function 1: Calculate monthly income
def calculate_monthly_income(annual_income):
    monthly_income = annual_income / 12
    return monthly_income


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
    if applicant["age"] <= 0:
        return False

    # Check valid annual income
    if applicant["annual_income"] < 0:
        return False

    # Check valid existing debt
    if applicant["existing_debt"] < 0:
        return False

    # Check employment status
    if applicant["employment"].strip() == "":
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
            return value

        except ValueError:
            print("Invalid input! Please enter a valid number.")
# Credit Card Applicant Information

applicant = {
    "name": "Arun",
    "age": 25,
    "annual_income": 480000,
    "employment": "Employed",
    "existing_debt": 50000
}

# Calculate monthly income
monthly_income = applicant["annual_income"] / 12

# Display applicant details
print("===== CREDIT CARD APPLICANT DETAILS =====")

print("Name:", applicant["name"])
print("Age:", applicant["age"])
print("Annual Income:", applicant["annual_income"])
print("Monthly Income:", monthly_income)
print("Employment:", applicant["employment"])
print("Existing Debt:", applicant["existing_debt"])
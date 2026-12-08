from applicant_functions import calculate_monthly_income

print("Welcome to Credit Card Approval Prediction System!")

project_name = "Credit Card Approval Prediction System"
developer = "Individual Developer"
development_days = 85

print("Project:", project_name)
print("Developer:", developer)
print("Development duration:", development_days, "days")

# Test imported applicant function
monthly_income = calculate_monthly_income(480000)

print("Monthly Income:", monthly_income)
from applicant_functions import (
    calculate_monthly_income,
    check_applicant_details,
    display_applicant_details
)

import database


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
# Create applicant information
applicant = {
    "name": "Kavya",
    "age": 24,
    "annual_income": 450000,
    "employment": "Salaried",
    "existing_debt": 15000
}

print("\nApplicant information created!")
# Validate and display applicant information
if check_applicant_details(applicant):
    print("Applicant details are valid!")
    display_applicant_details(applicant)
else:
    print("Invalid applicant details!")
# Ask whether to register the applicant
choice = input("\nDo you want to register this applicant? (yes/no): ")

if choice.lower() == "yes":

    database.insert_applicant(
        applicant["name"],
        applicant["age"],
        applicant["annual_income"],
        applicant["employment"],
        applicant["existing_debt"]
    )

else:
    print("Applicant registration skipped!")


# Retrieve all applicants from database
print("\n===== REGISTERED APPLICANTS =====")

applicants = database.get_all_applicants()
for record in applicants:
    print(record)

# Applicant management menu

while True:

    print("\n===== APPLICANT MANAGEMENT =====")
    print("1. Update applicant income")
    print("2. Delete applicant")
    print("3. Exit")

    management_choice = input("Enter your choice: ")

    if management_choice == "1":

        applicant_id = int(input("Enter applicant ID: "))
        new_income = float(input("Enter new annual income: "))

        database.update_applicant_income(applicant_id, new_income)

    elif management_choice == "2":

        applicant_id = int(input("Enter applicant ID to delete: "))

        confirmation = input("Are you sure? (yes/no): ")

        if confirmation.lower() == "yes":
            database.delete_applicant(applicant_id)
        else:
            print("Deletion cancelled!")

    elif management_choice == "3":

        print("Exiting applicant management!")
        break

    else:
        print("Invalid choice!")
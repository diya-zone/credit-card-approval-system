from applicant_functions import (
    calculate_monthly_income,
    check_applicant_details,
    display_applicant_details,
    get_valid_integer,
    get_valid_float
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
# Get applicant information from user

print("\n===== APPLICANT REGISTRATION =====")

name = input("Enter applicant name: ").strip()
age = get_valid_integer("Enter age: ")
annual_income = get_valid_float("Enter annual income: ")
employment = input("Enter employment status: ").strip().lower()
existing_debt = get_valid_float("Enter existing debt: ")
# Store applicant information in dictionary

applicant = {
    "name": name,
    "age": age,
    "annual_income": annual_income,
    "employment": employment,
    "existing_debt": existing_debt
}
# Validate and display applicant information
if check_applicant_details(applicant):

    print("Applicant details are valid!")
    display_applicant_details(applicant)

    choice = input("\nDo you want to register this applicant? (yes/no): ")

    if choice.strip().lower() == "yes":
        database.insert_applicant(
            applicant["name"],
            applicant["age"],
            applicant["annual_income"],
            applicant["employment"],
            applicant["existing_debt"]
        )
    else:
        print("Applicant registration skipped!")

else:
    print("Invalid applicant details!")
    print("Applicant cannot be registered.")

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
import sqlite3
def connect_database():
    connection = sqlite3.connect("credit_approval.db")
    return connection
def create_applicants_table():
    connection = connect_database()

    cursor = connection.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS applicants (
        applicant_id INTEGER PRIMARY KEY AUTOINCREMENT,
        applicant_name TEXT NOT NULL,
        age INTEGER,
        annual_income REAL,
        employment_status TEXT,
        debt REAL
    )
    """)

    connection.commit()
    connection.close()

    print("Applicants table created successfully!")
def insert_applicant(name, age, annual_income, employment_status, debt):
    connection = connect_database()
    cursor = connection.cursor()

    # Check whether the same applicant already exists
    cursor.execute("""
    SELECT *
    FROM applicants
    WHERE applicant_name = ?
    AND age = ?
    AND annual_income = ?
    AND employment_status = ?
    AND debt = ?
    """, (name, age, annual_income, employment_status, debt))

    existing_applicant = cursor.fetchone()

    if existing_applicant:
        print("Applicant already registered!")

    else:
        cursor.execute("""
        INSERT INTO applicants
        (applicant_name, age, annual_income, employment_status, debt)
        VALUES (?, ?, ?, ?, ?)
        """, (name, age, annual_income, employment_status, debt))

        connection.commit()
        print("Applicant inserted successfully!")

    connection.close()
def get_all_applicants():
    connection = connect_database()

    cursor = connection.cursor()

    cursor.execute("""
    SELECT *
    FROM applicants
    """)

    applicants = cursor.fetchall()

    connection.close()

    return applicants
def update_applicant_income(applicant_id, new_income):
    connection = connect_database()
    cursor = connection.cursor()

    cursor.execute("""
    UPDATE applicants
    SET annual_income = ?
    WHERE applicant_id = ?
    """, (new_income, applicant_id))

    if cursor.rowcount > 0:
        connection.commit()
        print("Applicant income updated successfully!")
    else:
        print("Applicant ID not found!")

    connection.close()
def delete_applicant(applicant_id):
    connection = connect_database()
    cursor = connection.cursor()

    cursor.execute("""
    DELETE FROM applicants
    WHERE applicant_id = ?
    """, (applicant_id,))

    if cursor.rowcount > 0:
        connection.commit()
        print("Applicant deleted successfully!")
    else:
        print("Applicant ID not found!")

    connection.close()
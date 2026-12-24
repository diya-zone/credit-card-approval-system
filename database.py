import sqlite3
def connect_database():
    connection = sqlite3.connect("credit_approval.db")
    connection.execute("PRAGMA foreign_keys = ON")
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
# Function: Check whether an applicant exists

def applicant_exists(applicant_id):

    connection = connect_database()
    cursor = connection.cursor()

    cursor.execute("""
    SELECT 1
    FROM applicants
    WHERE applicant_id = ?
    """, (applicant_id,))

    result = cursor.fetchone()

    connection.close()

    return result is not None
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
def create_predictions_table():
    connection = connect_database()
    cursor = connection.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS predictions (
        prediction_id INTEGER PRIMARY KEY AUTOINCREMENT,
        applicant_id INTEGER NOT NULL,
        decision TEXT NOT NULL,
        approval_probability REAL NOT NULL,
        risk_level TEXT NOT NULL,
        FOREIGN KEY (applicant_id) REFERENCES applicants(applicant_id)
    )
    """)

    connection.commit()
    connection.close()

    print("Predictions table created successfully!")
def insert_prediction(applicant_id, decision, approval_probability, risk_level):
    connection = connect_database()
    cursor = connection.cursor()

    cursor.execute("""
    INSERT INTO predictions
    (applicant_id, decision, approval_probability, risk_level)
    VALUES (?, ?, ?, ?)
    """, (applicant_id, decision, approval_probability, risk_level))

    connection.commit()
    connection.close()

    print("Prediction result saved successfully!")
def get_applicant_predictions(applicant_id):

    connection = connect_database()
    cursor = connection.cursor()

    cursor.execute("""
    SELECT *
    FROM predictions
    WHERE applicant_id = ?
    ORDER BY prediction_id DESC
    """, (applicant_id,))

    predictions = cursor.fetchall()

    connection.close()

    return predictions
def get_applicant_prediction_details(applicant_id):

    connection = connect_database()
    cursor = connection.cursor()

    cursor.execute("""
    SELECT
        applicants.applicant_name,
        predictions.prediction_id,
        predictions.decision,
        predictions.approval_probability,
        predictions.risk_level
    FROM applicants
    JOIN predictions
    ON applicants.applicant_id = predictions.applicant_id
    WHERE applicants.applicant_id = ?
    ORDER BY predictions.prediction_id DESC
    """, (applicant_id,))

    results = cursor.fetchall()

    connection.close()

    return results
def get_applicant_by_id(applicant_id):

    connection = connect_database()
    cursor = connection.cursor()

    cursor.execute("""
    SELECT *
    FROM applicants
    WHERE applicant_id = ?
    """, (applicant_id,))

    applicant = cursor.fetchone()

    connection.close()

    return applicant
def get_prediction_counts():

    connection = connect_database()
    cursor = connection.cursor()

    cursor.execute("""
    SELECT
        applicants.applicant_id,
        applicants.applicant_name,
        COUNT(predictions.prediction_id) AS total_predictions
    FROM applicants
    LEFT JOIN predictions
    ON applicants.applicant_id = predictions.applicant_id
    GROUP BY applicants.applicant_id, applicants.applicant_name
    """)

    results = cursor.fetchall()

    connection.close()

    return results
def get_applicant_financial_statistics():

    connection = connect_database()
    cursor = connection.cursor()

    cursor.execute("""
    SELECT
        COUNT(*) AS total_applicants,
        AVG(annual_income) AS average_income,
        MAX(annual_income) AS highest_income,
        MIN(annual_income) AS lowest_income
    FROM applicants
    """)

    statistics = cursor.fetchone()

    connection.close()

    return statistics
def get_employment_statistics():
    connection = connect_database()
    cursor = connection.cursor()

    cursor.execute("""
    SELECT
        employment_status,
        COUNT(*) AS total_applicants,
        AVG(annual_income) AS average_income
    FROM applicants
    GROUP BY employment_status
    """)

    statistics = cursor.fetchall()

    connection.close()

    return statistics
def get_normalized_employment_statistics():
    connection = connect_database()
    cursor = connection.cursor()

    cursor.execute("""
    SELECT
        UPPER(employment_status) AS employment_category,
        COUNT(*) AS total_applicants,
        AVG(annual_income) AS average_income
    FROM applicants
    GROUP BY UPPER(employment_status)
    """)

    statistics = cursor.fetchall()

    connection.close()

    return statistics
def get_employment_categories_with_multiple_applicants():
    connection = connect_database()
    cursor = connection.cursor()

    cursor.execute("""
    SELECT
        UPPER(employment_status) AS employment_category,
        COUNT(*) AS total_applicants
    FROM applicants
    GROUP BY UPPER(employment_status)
    HAVING COUNT(*) > 1
    """)

    statistics = cursor.fetchall()

    connection.close()

    return statistics
def get_applicants_by_income():
    connection = connect_database()
    cursor = connection.cursor()

    cursor.execute("""
    SELECT
        applicant_id,
        applicant_name,
        annual_income
    FROM applicants
    ORDER BY annual_income DESC
    """)

    applicants = cursor.fetchall()

    connection.close()

    return applicants
def get_top_income_applicants():
    connection = connect_database()
    cursor = connection.cursor()

    cursor.execute("""
    SELECT
        applicant_id,
        applicant_name,
        annual_income
    FROM applicants
    ORDER BY annual_income DESC
    LIMIT 3
    """)

    applicants = cursor.fetchall()

    connection.close()

    return applicants
def get_unique_employment_statuses():
    connection = connect_database()
    cursor = connection.cursor()

    cursor.execute("""
    SELECT DISTINCT employment_status
    FROM applicants
    """)

    statuses = cursor.fetchall()

    connection.close()

    return statuses
def get_applicant_prediction_summary(applicant_id):

    connection = connect_database()
    cursor = connection.cursor()

    cursor.execute("""
    SELECT
        COUNT(*) AS total_predictions,
        SUM(CASE WHEN decision = 'APPROVED' THEN 1 ELSE 0 END) AS approved_count,
        SUM(CASE WHEN decision = 'REJECTED' THEN 1 ELSE 0 END) AS rejected_count
    FROM predictions
    WHERE applicant_id = ?
    """, (applicant_id,))

    summary = cursor.fetchone()

    connection.close()

    return summary
def get_overall_prediction_statistics():

    connection = connect_database()
    cursor = connection.cursor()

    # Get total applicants
    cursor.execute("""
    SELECT COUNT(*)
    FROM applicants
    """)

    total_applicants = cursor.fetchone()[0]

    # Get overall prediction statistics
    cursor.execute("""
    SELECT
        COUNT(*),
        SUM(CASE WHEN decision = 'APPROVED' THEN 1 ELSE 0 END),
        SUM(CASE WHEN decision = 'REJECTED' THEN 1 ELSE 0 END),
        AVG(approval_probability)
    FROM predictions
    """)

    statistics = cursor.fetchone()

    connection.close()

    return (
        total_applicants,
        statistics[0],
        statistics[1] or 0,
        statistics[2] or 0,
        statistics[3] or 0
    )
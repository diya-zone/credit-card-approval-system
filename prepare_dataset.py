import pandas as pd

# 1. Load datasets
applications = pd.read_csv("data/application_record (1).csv")
credit_history = pd.read_csv("data/credit_record (1).csv")

print("Datasets loaded successfully!")

# 2. Remove applicants with conflicting duplicate application records
duplicate_ids = applications.loc[
    applications["ID"].duplicated(keep=False), "ID"
].unique()

applications = applications[
    ~applications["ID"].isin(duplicate_ids)
].copy()

print("Duplicate applicants removed:", len(duplicate_ids))

# 3. Create repayment-risk labels
credit_history["STATUS"] = credit_history["STATUS"].astype(str)

# Statuses 2, 3, 4 and 5 indicate delays of more than 30 days
credit_history["HIGH_RISK_RECORD"] = (
    credit_history["STATUS"].isin(["2", "3", "4", "5"])
).astype(int)

# 4. Create one risk label per applicant
risk_labels = credit_history.groupby("ID")["HIGH_RISK_RECORD"].max()

risk_labels = risk_labels.reset_index()

risk_labels.rename(
    columns={"HIGH_RISK_RECORD": "CREDIT_RISK"},
    inplace=True
)

# 5. Keep applicants with observed repayment records
observed_ids = set(
    credit_history[
        credit_history["STATUS"].isin(["0", "1", "2", "3", "4", "5"])
    ]["ID"]
)

applications = applications[
    applications["ID"].isin(observed_ids)
].copy()

# 6. Combine application information and risk labels
dataset = applications.merge(
    risk_labels,
    on="ID",
    how="inner"
)

# 7. Add readable risk categories
dataset["RISK_CATEGORY"] = dataset["CREDIT_RISK"].map({
    0: "LOW RISK",
    1: "HIGH RISK"
})

# 8. Save cleaned dataset
dataset.to_csv("data/cleaned_credit_dataset.csv", index=False)

# 9. Display results
print("\nFINAL DATASET PREPARATION")
print("--------------------------------")
print("Total applicants:", len(dataset))
print("\nRisk distribution:")
print(dataset["RISK_CATEGORY"].value_counts())

print("\nMissing values:")
print(dataset.isnull().sum())

print("\nSaved to: data/cleaned_credit_dataset.csv")
# Credit Card Approval Prediction System

### An End-to-End Machine Learning Application for Historical Credit Repayment Risk Assessment

The **Credit Card Approval Prediction System** is an end-to-end machine learning project that analyses applicant information and historical credit repayment records to estimate repayment risk.

The project integrates data preprocessing, machine learning, model evaluation, model explainability, a FastAPI backend, an interactive web interface, and a Power BI analytics dashboard.

---

## 1. Project Overview

Credit card approval and credit risk assessment are important processes in the financial industry. Financial institutions analyse applicant information and previous repayment behaviour to understand potential credit risk.

This project develops a machine learning-based application that:

- Analyses applicant information.
- Processes historical credit repayment records.
- Identifies patterns associated with repayment risk.
- Trains and evaluates multiple machine learning models.
- Estimates the probability of belonging to a high-risk category.
- Presents prediction results through a web application.
- Provides analytical insights through a Power BI dashboard.

The project is developed for educational and research purposes.

**Important Note:** Although the project is titled Credit Card Approval Prediction System, its current Kaggle-based prediction workflow estimates historical repayment risk rather than making actual bank credit approval decisions.

---

## 2. Project Objectives

The main objectives are:

- Understand and preprocess real-world financial datasets.
- Combine applicant information with historical credit records.
- Handle missing values and imbalanced classification data.
- Develop and compare different machine learning algorithms.
- Evaluate models using appropriate classification metrics.
- Build an API for generating predictions.
- Develop a user-friendly web interface.
- Visualise credit risk patterns using Power BI.
- Explore model interpretability and feature importance.

---

## 3. Key Features

### Machine Learning

- Data cleaning and preprocessing.
- Feature engineering.
- Handling imbalanced datasets.
- Logistic Regression.
- Random Forest.
- Balanced Random Forest.
- Classification threshold evaluation.
- Model performance comparison.

### Web Application

- Applicant information input form.
- Backend integration using FastAPI.
- Machine learning-based risk prediction.
- Estimated high-risk probability.
- Risk category output.
- Prediction threshold display.

### Data Analytics

- Interactive Power BI dashboard.
- Applicant distribution analysis.
- High-risk and low-risk comparison.
- Risk analysis by education.
- Risk analysis by occupation.
- Risk analysis by age group.
- Risk analysis by income group.
- Interactive dashboard filters.

### Model Explainability

- Feature importance analysis.
- SHAP-based model interpretation.
- Model evaluation visualisations.
- Classification threshold performance analysis.

---

## 4. Technologies Used

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Data Processing | Pandas, NumPy |
| Machine Learning | Scikit-learn |
| Model Explainability | SHAP |
| Backend | FastAPI |
| Frontend | HTML, CSS, JavaScript |
| Database | SQLite |
| Data Visualisation | Matplotlib |
| Business Intelligence | Microsoft Power BI |
| API Server | Uvicorn |
| Containerisation | Docker |
| Version Control | Git and GitHub |

---

## 5. Dataset Description

This project uses two publicly available datasets for different machine learning workflows.

### Dataset 1: UCI Credit Approval Dataset

**Source:** UCI Machine Learning Repository

**Creator:** J. R. Quinlan

**Year:** 1987

**Files included in this repository:**

- `crx.data`
- `crx.names`

**Dataset Information:**

- 690 records.
- 16 original attributes (A1–A16).
- 15 input attributes.
- 1 target attribute representing the original approval outcome.

The dataset contains a mixture of numerical and categorical attributes, including missing values.

**Licence:** Creative Commons Attribution 4.0 International (CC BY 4.0).

**Source:** https://archive.ics.uci.edu/dataset/27/credit+approval

**Citation:**

Quinlan, J. (1987). Credit Approval [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5FS30.

### Dataset 2: Kaggle Credit Card Approval Prediction Dataset

**Source:** Kaggle

**Uploader:** rikdifos

**Original Files:**

- `application_record.csv`
- `credit_record.csv`

This dataset contains two related tables.

**Application Record**

Contains applicant information, including:

- Gender
- Age
- Annual income
- Education
- Employment information
- Occupation
- Family status
- Housing information
- Number of children
- Family members

**Credit Record**

Contains historical credit repayment information, including:

- Applicant ID
- Month balance
- Repayment status

The two tables are connected using the applicant ID.

**Licence:** CC0 – Public Domain, as indicated on the Kaggle dataset page. The original data provenance is unknown, so licensing and redistribution conditions should be independently reviewed.

**Source:** https://www.kaggle.com/datasets/rikdifos/credit-card-approval-prediction

**Dataset Availability:**

The Kaggle applicant-level CSV files are not included in this GitHub repository.

They were excluded to avoid redistributing applicant-level data without independently verified provenance and redistribution conditions.

Users who wish to reproduce the Kaggle-based modelling workflow must obtain the dataset separately from its original Kaggle source and place the required CSV files inside the local `data/` directory.

These CSV files are excluded from Git tracking through `.gitignore`.

**Important:** The Kaggle uploader states that the original data provenance is unknown. Therefore, the dataset should not be treated as verified information from a particular bank or financial institution.

### Prepared Dataset

The application and credit record tables were cleaned, combined, and processed to generate:

`cleaned_credit_dataset.csv`

The prepared dataset contains:

| Description | Value |
|---|---:|
| Total records | 32,002 |
| Applicant features | 13 |
| Low-risk records | 31,386 |
| High-risk records | 616 |

The prepared dataset was used for the main credit risk modelling workflow.

**Note:** The prepared CSV file is generated locally during data preprocessing and is not included in this repository. Users must generate it using the provided preprocessing scripts and the separately obtained Kaggle datasets.

---

## 6. Machine Learning Approach

The project follows an end-to-end machine learning workflow.

### Step 1: Data Collection

Two datasets were collected from the UCI Machine Learning Repository and Kaggle.

### Step 2: Data Preprocessing

- Loaded the original datasets.
- Examined missing values.
- Checked duplicate applicant records.
- Cleaned and transformed the data.
- Combined application and credit history records.
- Prepared the final modelling dataset.

### Step 3: Target Variable Creation

The Kaggle dataset does not provide a ready-made high-risk/low-risk target.

Therefore, a target variable was constructed using historical repayment statuses.

For this project:

- Statuses 2–5 are treated as indicators of high-risk repayment history.
- Other observed statuses are treated as low-risk repayment history.

The prepared dataset contains:

- 31,386 low-risk records.
- 616 high-risk records.

This is a project-defined historical repayment-risk label, not a verified bank credit-risk classification.

### Step 4: Feature Selection

Applicant information was used to develop the model.

The final prepared dataset contains 13 applicant features.

### Step 5: Handling Class Imbalance

The dataset contains significantly more low-risk records than high-risk records.

Class imbalance was considered during model development using techniques such as class weighting.

### Step 6: Model Training

The following algorithms were explored:

- Logistic Regression
- Random Forest
- Balanced Random Forest

### Step 7: Model Evaluation

Models were evaluated using:

- Accuracy
- Precision
- Recall
- F1-score
- ROC-AUC
- PR-AUC
- Confusion Matrix

### Step 8: Threshold Evaluation

Different classification thresholds were examined to understand the trade-off between identifying high-risk applicants and avoiding false positive predictions.

A threshold of 0.40 was selected for the current application.

---

## 7. Model Performance

The selected Random Forest model produced the following reported holdout evaluation results:

| Evaluation Metric | Score |
|---|---:|
| Accuracy | 96% |
| ROC-AUC | 0.7654 |
| PR-AUC | 0.1323 |
| High-Risk Precision | 0.178 |
| High-Risk Recall | 0.358 |
| High-Risk F1-Score | 0.238 |

**Selected Model Configuration:**

- Algorithm: Random Forest
- Number of estimators: 300
- Class weighting: `balanced_subsample`
- Minimum samples per leaf: 3
- Classification threshold: 0.40

**Important Interpretation:**

Although the model achieves 96% accuracy, its high-risk precision and recall are considerably lower.

This means the model still has limitations in identifying high-risk cases correctly.

Accuracy alone is not sufficient to evaluate this highly imbalanced dataset. PR-AUC, precision, recall, and F1-score are also important.

These results are experimental and should not be interpreted as evidence of production-level credit risk performance.

---

## 8. System Architecture and Workflow

The project follows this workflow:

1. Applicant enters information through the frontend.
2. The frontend sends the information to the FastAPI backend.
3. The backend validates and processes the input.
4. The machine learning model generates a risk prediction.
5. The application returns the predicted risk category and estimated high-risk probability.
6. The prediction result is displayed on the frontend.

### Overall Architecture

```text
       APPLICANT
           |
           v
    WEB APPLICATION
      HTML / CSS
           |
           v
      FASTAPI BACKEND
           |
           v
     INPUT VALIDATION
           |
           v
    DATA PREPROCESSING
           |
           v
    RANDOM FOREST MODEL
           |
           v
      RISK PREDICTION
           |
           v
    PREDICTION RESULT
           |
           v
       WEB INTERFACE
```

The project also uses SQLite for storing applicant and prediction information.

Power BI is used separately to analyse the prepared dataset and generate interactive visual reports.

---

## 9. Project Structure

```text
credit-card-approval-system/
|
|-- data/
|   |-- crx.data
|   |-- crx.names
|
|-- frontend/
|   |-- index.html
|   |-- style.css
|
|-- powerbi/
|   |-- dashboard_description.md
|   |-- dashboard_preview.png
|
|-- api.py
|-- applicant_functions.py
|-- data_preprocessing.py
|-- database.py
|-- input_validation.py
|-- main.py
|-- model_config.py
|-- model_training.py
|-- new_prediction.py
|-- prediction.py
|-- prepare_dataset.py
|-- evaluate_thresholds.py
|-- final_threshold_evaluation.py
|-- train_balanced_model.py
|-- train_logistic_model.py
|-- train_new_model.py
|-- feature_importance.png
|-- shap_summary.png
|-- shap_waterfall.png
|-- threshold_performance.png
|-- Dockerfile
|-- .dockerignore
|-- .gitignore
\-- requirements.txt
```

---

## 10. Installation and Execution

Follow these steps to set up and run the project locally.

### Step 1: Clone the Repository

```bash
git clone https://github.com/diya-zone/credit-card-approval-system.git
```

### Step 2: Navigate to the Project

```bash
cd credit-card-approval-system
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 4: Activate the Virtual Environment

For Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Obtain the Kaggle Dataset

Download the Kaggle Credit Card Approval Prediction dataset from:

https://www.kaggle.com/datasets/rikdifos/credit-card-approval-prediction

Place the two downloaded CSV files inside the project's `data/` directory.

The preprocessing script expects the following exact filenames:

```text
data/
|-- application_record (1).csv
|-- credit_record (1).csv
```

Rename the downloaded files to these filenames if necessary.

### Step 7: Prepare the Dataset

Run the preprocessing script:

```bash
python prepare_dataset.py
```

This generates:

```text
data/cleaned_credit_dataset.csv
```

### Step 8: Train the Machine Learning Model

Run the model training script:

```bash
python train_new_model.py
```

This generates the trained model file:

```text
credit_risk_model.pkl
```

The trained model is required by the current Kaggle-based prediction workflow.

### Step 9: Start the Backend

Run the FastAPI backend:

```bash
uvicorn api:app --reload --port 8001
```

The FastAPI backend will be available at:

http://127.0.0.1:8001

**API documentation:**

http://127.0.0.1:8001/docs

### Step 10: Start the Frontend

Open another terminal in the project directory and activate the virtual environment if necessary.

Execute:

```bash
python -m http.server 5501 --directory frontend
```

Open the application in your browser:

http://127.0.0.1:5501/index.html

**Note:** The Kaggle dataset and trained model files are not included in this repository. They must be generated locally by following the steps above before starting the backend.

---

## 11. Power BI Dashboard

An interactive Power BI dashboard was developed to explore applicant characteristics and historical repayment-risk patterns.

### Dashboard Highlights

**Key Performance Indicators**

- Total Applicants
- High-Risk Applicants
- Low-Risk Applicants

**Risk Distribution**

- Low-risk proportion.
- High-risk proportion.

**Risk Analysis**

- High-risk proportion by income type.
- High-risk proportion by education.
- High-risk proportion by occupation.
- High-risk proportion by age group.
- High-risk proportion by income group.

**Interactive Filters**

- Gender
- Education
- Income Type

The dashboard helps users explore how historical risk categories are distributed across different applicant groups.

**Dashboard File:**

The Power BI dashboard file is maintained locally and is not included in this repository. A preview image is available at `powerbi/dashboard_preview.png`.

---

## 12. Model Explainability and Visualisation

Model explainability techniques were explored to understand the factors influencing model predictions.

The project includes:

- Feature importance visualisation.
- SHAP summary plot.
- SHAP waterfall plot.
- Threshold performance comparison.

These visualisations help examine model behaviour and understand how input features contribute to predictions.

**Visualisation Files:**

- `feature_importance.png`
- `shap_summary.png`
- `shap_waterfall.png`
- `threshold_performance.png`

---

## 13. Limitations and Future Improvements

### Current Limitations

- The Kaggle dataset has unknown original data provenance.
- The dataset contains a significant class imbalance.
- High-risk prediction precision and recall require improvement.
- The target variable is constructed from historical repayment statuses.
- Historical repayment behaviour does not guarantee future repayment behaviour.
- The model has not been validated using real financial institution data.
- The system is not designed for actual banking approval decisions.

### Future Improvements

- Explore more advanced machine learning algorithms.
- Improve high-risk class detection.
- Perform temporal validation using repayment history.
- Investigate additional feature engineering techniques.
- Improve model explainability.
- Enhance API security and validation.
- Add authentication and user management.
- Improve dashboard analytics.
- Deploy the application to a cloud platform.
- Evaluate performance on independently verified datasets.

---

## 14. Disclaimer

This project is developed strictly for educational and research purposes.

The system estimates historical repayment-risk categories using a project-defined target derived from historical credit records.

It does not represent an actual bank credit approval system, provide financial advice, or guarantee future repayment behaviour.

The model has not been validated for real-world financial decision-making and must not be used to approve or reject actual credit applications.

---

## 15. Author

**DIYANA B**

B.Tech – Artificial Intelligence and Data Science

GitHub: https://github.com/diya-zone

---

## Acknowledgements

- UCI Machine Learning Repository
- Kaggle
- Scikit-learn
- FastAPI
- Microsoft Power BI
- SHAP
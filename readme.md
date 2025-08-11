# Telco Customer Churn Prediction

## Project Overview
This project predicts which telecom customers are likely to cancel their service in the next month based on their account information, contract details, and subscribed services.

We use the **Telco Customer Churn** dataset from Kaggle and apply **data preprocessing, exploratory data analysis (EDA), feature engineering, and machine learning modeling** to build an accurate churn prediction system.

**Upcoming Features**:
- **Deployment**: The final model and simulator will be deployed as an interactive **Streamlit app**.

---

##  Repository Structure
```bash
├── Customer_Churn.ipynb      # Main notebook with data processing, EDA, and model building
├── pipeline_rf.joblib         # Saved Random Forest pipeline for predictions
├── preprocessor.joblib        # Saved pipeline for preprocessing the data
├── FeatureEngineering.py      # Custom class for adding engineered features
├── app.py                     # Streamlit app with What-If Simulator
├── README.md                  # Project documentation
└── Data.csv                   # Dataset

```

---

## Dataset
- **Source**: [Telco Customer Churn Dataset - Kaggle](https://www.kaggle.com/blastchar/telco-customer-churn)
- **Description**:
    - `gender`, `SeniorCitizen`, `Partner`, `Dependents`
    - `tenure`, `PhoneService`, `InternetService`, `Contract`, `PaymentMethod`
    - `MonthlyCharges`, `TotalCharges`, `Churn` (target variable)

---

## Methodology
- **Data Loading & Cleaning**
- **Exploratory Data Analysis (EDA)**
- **Feature Engineering & Encoding**
- **Model Training & Hyperparameter Tuning**
- **Evaluation (Accuracy, Precision, Recall, F1, ROC-AUC)**
- **Pipeline Saving for Deployment**

---

## Model Performance
**Best Model**: Random Forest Classifier

| Metric      | Score |
|-------------|-------|
| Accuracy    | 76%   |
| Precision   | 53.3%   |
| Recall      | 79.6%   |
| ROC-AUC     | 84.7%   |

---

## What-If Simulator

**File:** `app.py`  

The **What-If Simulator** allows users to interactively explore how changes in customer attributes affect churn probability.

### Features

- **Select key customer attributes:**
  - **Contract type** — Dropdown
  - **Monthly charges** — Slider
  - **Tenure** — Slider
  - **Payment method** — Dropdown
  - **Services subscribed** — Checkboxes

- **View churn probability:**
  - See predicted churn probability **before** and **after** a hypothetical change.

### Example Scenario
Switching from a **month-to-month contract** to a **1-year contract** reduces churn probability from **65% → 20%**.

### Technical Notes
- The simulator uses the saved pipeline **`pipeline_rf.joblib`** to ensure that:
  - Feature preprocessing is consistent with training.
  - Predictions are generated with the exact model used during development.

---

## Upcoming Work
- Deploy the final model & simulator to **Streamlit Cloud** or **Render**.

___

## How to Run the What-If Simulator
```bash
streamlit run app.py
```
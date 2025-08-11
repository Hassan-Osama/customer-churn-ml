# Telco Customer Churn Prediction

## Project Overview
This project predicts which telecom customers are likely to cancel their service in the next month based on their account information, contract details, and subscribed services.

We use the **Telco Customer Churn** dataset from Kaggle and apply **data preprocessing, exploratory data analysis (EDA), feature engineering, and machine learning modeling** to build an accurate churn prediction system.

**Upcoming Features**:
- **What-If Simulator**: An interactive feature that lets users change customer attributes (e.g., contract type, monthly charges) to see how churn probability changes.
- **Deployment**: The final model and simulator will be deployed as an interactive **Streamlit app**.

---

##  Repository Structure
```bash
├── Customer_Churn.ipynb # Main notebook with data processing, EDA, and model building
├── pipeline_rf.joblib # Saved Random Forest pipeline for predictions
├── preprocessor.joblib # Saved pipeline for preprocessing the data
├── README.md # Project documentation
└── Data.csv # Dataset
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

## Upcoming Work
- Implement **What-If Simulator** in Streamlit to allow interactive churn prediction scenarios.
- Deploy the final model & simulator to **Streamlit Cloud** or **Render**.
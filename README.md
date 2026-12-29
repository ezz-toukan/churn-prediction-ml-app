# Customer Churn Prediction App

A web application built with **Flask**, **SQLite**, and **Machine Learning** to predict whether a telecom customer is likely to churn based on their account details, contract, and subscribed services. Predictions are logged with each customer's ID for tracking and review.

## Features
- **Interactive Dark-Mode UI:** Clean form for entering customer details, service flags (8 checkboxes), and integer-based billing amounts.
- **ML Inference Pipeline:** Uses a serialized Scikit-Learn / XGBoost pipeline (`churn_pipeline.joblib`) with custom feature engineering (`avg_monthly`, `charge_diff`, `tenure_group`, `num_services`).
- **Decision Thresholding:** Classifies customers using a tuned probability threshold (`0.51`).
- **Prediction Logging:** Saves every prediction alongside `customer_id`, probability, and timestamp in a local SQLite database (`churn_predictions.db`).
- **History Dashboard:** Dedicated `/history` route displaying all past predictions in a formatted table.

## Project Structure
```text
churn_app/
├── templates/
│   ├── index.html          # Main prediction form & result display
│   └── history.html        # Logged prediction history table
├── app2.py                 # Flask server & prediction route logic
├── database.py             # SQLite initialization, insert & query functions
├── churn_pipeline.joblib   # Trained ML pipeline
├── Churn.ipynb             # Model training & evaluation notebook
├── telco_churn.csv         # Cleaned dataset
└── README.md

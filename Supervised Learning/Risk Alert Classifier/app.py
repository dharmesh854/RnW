
import streamlit as st
import pandas as pd
import joblib

st.set_page_config(page_title="Customer Risk Alert", page_icon="📊")
st.title("Customer Risk Alert Classifier")
st.write("Enter customer details to estimate the risk status.")

model = joblib.load("best_customer_risk_model.joblib")

with st.form("customer_form"):
    age = st.number_input("Age", min_value=18, max_value=100, value=30)
    gender = st.selectbox("Gender", ["Male", "Female", "Other"])
    region = st.selectbox("Region", ["North", "South", "East", "West", "Central"])
    employment_type = st.selectbox(
        "Employment Type",
        ["Salaried", "Self-Employed", "Student", "Unemployed", "Retired"]
    )
    annual_income_inr = st.number_input("Annual Income (INR)", min_value=0.0, value=400000.0)
    credit_score = st.number_input("Credit Score", min_value=0.0, value=650.0)
    credit_utilization_ratio = st.number_input(
        "Credit Utilization Ratio", min_value=0.0, max_value=1.0, value=0.30
    )
    missed_payments_12m = st.number_input("Missed Payments (12 months)", min_value=0, value=1)
    avg_late_payment_days = st.number_input("Average Late Payment Days", min_value=0.0, value=2.0)
    monthly_transaction_count = st.number_input("Monthly Transaction Count", min_value=0, value=25)
    monthly_spend_inr = st.number_input("Monthly Spend (INR)", min_value=0.0, value=20000.0)
    cash_advance_count_6m = st.number_input("Cash Advances (6 months)", min_value=0, value=0)
    complaints_last_6m = st.number_input("Complaints (6 months)", min_value=0, value=0)
    failed_login_attempts_3m = st.number_input("Failed Login Attempts (3 months)", min_value=0, value=0)
    account_tenure_months = st.number_input("Account Tenure (months)", min_value=0, value=24)
    debt_balance_inr = st.number_input("Debt Balance (INR)", min_value=0, value=20000)
    days_since_last_transaction = st.number_input(
        "Days Since Last Transaction", min_value=0, value=7
    )

    submitted = st.form_submit_button("Predict Risk")

if submitted:
    customer = pd.DataFrame([{
        "age": age,
        "gender": gender,
        "region": region,
        "employment_type": employment_type,
        "annual_income_inr": annual_income_inr,
        "credit_score": credit_score,
        "credit_utilization_ratio": credit_utilization_ratio,
        "missed_payments_12m": missed_payments_12m,
        "avg_late_payment_days": avg_late_payment_days,
        "monthly_transaction_count": monthly_transaction_count,
        "monthly_spend_inr": monthly_spend_inr,
        "cash_advance_count_6m": cash_advance_count_6m,
        "complaints_last_6m": complaints_last_6m,
        "failed_login_attempts_3m": failed_login_attempts_3m,
        "account_tenure_months": account_tenure_months,
        "debt_balance_inr": debt_balance_inr,
        "days_since_last_transaction": days_since_last_transaction
    }])

    prediction = int(model.predict(customer)[0])
    probability = float(model.predict_proba(customer)[0, 1])

    st.metric("Estimated High Risk Probability", f"{probability:.1%}")
    if prediction == 1:
        st.error("Prediction: HIGH RISK")
    else:
        st.success("Prediction: LOW RISK")
    st.caption("This is a model estimate, not a final financial decision.")

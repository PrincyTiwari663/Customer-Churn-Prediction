import streamlit as st
import pandas as pd
import joblib

# Load trained model

pipeline = joblib.load("models/customer_churn_pipeline.pkl")

st.set_page_config(page_title="Customer Churn Prediction")

st.title("📊 Customer Churn Prediction")
st.write("Enter customer details to predict whether the customer is likely to churn.")

# ------------------------
# User Inputs
# ------------------------

gender = st.selectbox("Gender", ["Female", "Male"])

senior = st.selectbox(
    "Senior Citizen",
    ["No", "Yes"]
)

partner = st.selectbox(
    "Partner",
    ["No", "Yes"]
)

dependents = st.selectbox(
    "Dependents",
    ["No", "Yes"]
)

tenure = st.slider(
    "Tenure (Months)",
    0,
    72,
    12
)

contract = st.selectbox(
    "Contract",
    [
        "Month-to-month",
        "One year",
        "Two year"
    ]
)
paperless = st.selectbox(
    "Paperless Billing",
    ["No", "Yes"]
)

internet = st.selectbox(
    "Internet Service",
    [
        "DSL",
        "Fiber optic",
        "No"
    ]
)

monthly = st.number_input(
    "Monthly Charges",
    0.0,
    200.0,
    70.0
)

total = st.number_input(
    "Total Charges",
    0.0,
    10000.0,
    1000.0
)

payment = st.selectbox(
    "Payment Method",
    [
        "Electronic check",
        "Mailed check",
        "Bank transfer (automatic)",
        "Credit card (automatic)"
    ]
)

# ------------------------
# Encoding
# ------------------------

gender = 0 if gender == "Female" else 1

senior = 1 if senior == "Yes" else 0

partner = 1 if partner == "Yes" else 0

dependents = 1 if dependents == "Yes" else 0

paperless = 1 if paperless == "Yes" else 0

contract_map = {
    "Month-to-month":0,
    "One year":1,
    "Two year":2
}

internet_map = {
    "DSL":0,
    "Fiber optic":1,
    "No":2
}

payment_map = {
    "Electronic check":0,
    "Mailed check":1,
    "Bank transfer (automatic)":2,
    "Credit card (automatic)":3
}

contract = contract_map[contract]
internet = internet_map[internet]
payment = payment_map[payment]

# ------------------------
# Create DataFrame
# ------------------------

input_data = pd.DataFrame({

    "Gender":[gender],
    "Senior Citizen":[senior],
    "Partner":[partner],
    "Dependents":[dependents],
    "Tenure Months":[tenure],
    "Contract":[contract],
    "Paperless Billing":[paperless],
    "Internet Service":[internet],
    "Monthly Charges":[monthly],
    "Total Charges":[total],
    "Payment Method":[payment]

})

# ------------------------
# Prediction
# ------------------------

if st.button("Predict"):

    prediction = pipeline.predict(input_data)

    probability = pipeline.predict_proba(input_data)[0][1]

    st.subheader("Prediction Result")

    if prediction[0] == 1:
        st.error("⚠️ Likely to Churn")
    else:
        st.success("✅ Likely to Stay")

    st.write(f"Churn Probability: {probability:.2%}")
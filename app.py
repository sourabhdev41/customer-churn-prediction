import os
import joblib
import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt

st.set_page_config(page_title="Customer Churn Predictor", page_icon="📊", layout="wide")
st.title("Customer Churn Prediction")
st.caption("Machine-learning dashboard to estimate customer churn risk.")

MODEL_PATH = "churn_model.joblib"
DATA_PATH = "customer_churn.csv"

@st.cache_resource
def load_model():
    if not os.path.exists(MODEL_PATH):
        st.error("Model not found. Run: python train_model.py")
        st.stop()
    return joblib.load(MODEL_PATH)

model = load_model()
tab1, tab2 = st.tabs(["Predict a customer", "Dataset insights"])

with tab1:
    st.subheader("Customer details")
    c1, c2 = st.columns(2)
    with c1:
        tenure = st.slider("Tenure (months)", 0, 72, 12)
        monthly = st.number_input("Monthly charges", min_value=0.0, max_value=500.0, value=70.0)
        contract = st.selectbox("Contract type", ["Month-to-month", "One year", "Two year"])
        internet = st.selectbox("Internet service", ["Fiber optic", "DSL", "No"])
    with c2:
        support = st.selectbox("Tech support", ["Yes", "No"])
        payment = st.selectbox("Payment method", ["Electronic check", "Mailed check", "Bank transfer", "Credit card"])
        paperless = st.selectbox("Paperless billing", ["Yes", "No"])
        senior = st.selectbox("Senior citizen", [0, 1], format_func=lambda x: "Yes" if x else "No")

    if st.button("Predict churn risk", type="primary"):
        sample = pd.DataFrame([{
            "tenure_months": tenure, "monthly_charges": monthly,
            "contract_type": contract, "internet_service": internet,
            "tech_support": support, "payment_method": payment,
            "paperless_billing": paperless, "senior_citizen": senior
        }])
        probability = float(model.predict_proba(sample)[0][1])
        prediction = int(probability >= 0.5)
        st.metric("Estimated churn probability", f"{probability:.1%}")
        if prediction:
            st.error("High churn risk: this customer is predicted to leave.")
        else:
            st.success("Lower churn risk: this customer is predicted to stay.")
        st.caption("This is a model estimate, not a guarantee. Validate with real business data.")

with tab2:
    if os.path.exists(DATA_PATH):
        data = pd.read_csv(DATA_PATH)
        a,b,c = st.columns(3)
        a.metric("Customers", f"{len(data):,}")
        b.metric("Churn rate", f"{data.churn.mean():.1%}")
        c.metric("Average monthly charges", f"${data.monthly_charges.mean():.2f}")
        st.write("Churn by contract type")
        rates = data.groupby("contract_type")["churn"].mean().sort_values(ascending=False)
        st.bar_chart(rates)
        st.write("Sample records")
        st.dataframe(data.head(20), use_container_width=True)
    else:
        st.info("Place customer_churn.csv in this folder to view dataset insights.")

import joblib
import pandas as pd

model = joblib.load("churn_model.joblib")
customer = {
    "tenure_months": 8,
    "monthly_charges": 89.50,
    "contract_type": "Month-to-month",
    "internet_service": "Fiber optic",
    "tech_support": "No",
    "payment_method": "Electronic check",
    "paperless_billing": "Yes",
    "senior_citizen": 0
}
row = pd.DataFrame([customer])
probability = model.predict_proba(row)[0][1]
print(f"Estimated churn probability: {probability:.1%}")
print("Prediction:", "CHURN" if probability >= 0.5 else "STAY")

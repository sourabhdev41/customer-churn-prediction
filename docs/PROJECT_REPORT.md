# Project Report: Customer Churn Prediction

## 1. Introduction

Customer churn occurs when a customer stops using a company's product or service. Churn can reduce recurring revenue and increase the cost of acquiring replacement customers. A classification model can help identify patterns associated with customers who leave.

This project demonstrates a supervised machine-learning workflow that predicts a binary target:
- `0`: customer stays
- `1`: customer churns

The supplied data is synthetic and is intended for learning and demonstration.

## 2. Problem statement

Build a Python classification system that uses historical customer attributes to estimate the likelihood that a customer will leave a service.

## 3. Objectives

- Prepare customer data for machine learning.
- Identify useful behavioural and account-related input features.
- Train a classification model.
- Evaluate model performance using multiple metrics.
- Provide an interactive interface for predictions.
- Explain the limitations of the results.

## 4. Tools and technologies

| Tool | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | Loading and manipulating tabular data |
| scikit-learn | Preprocessing, model training and evaluation |
| Random Forest | Classification algorithm |
| Joblib | Saving and loading the trained pipeline |
| Streamlit | Interactive web dashboard |
| Matplotlib | Plotting library dependency |

## 5. Dataset and input features

The sample CSV contains 1,200 generated records. Input features include customer tenure, monthly charges, contract type, internet service, technical support, payment method, paperless billing and senior-citizen indicator. The target column is `churn`.

See `DATA_DICTIONARY.md` for complete definitions.

## 6. Methodology

### Step 1: Data loading

Pandas loads the CSV file. `customer_id` is an identifier and is excluded from model training. The `churn` column is separated as the target.

### Step 2: Preprocessing

The pipeline identifies numerical and categorical columns:
- Numerical values are filled using the median when missing.
- Categorical values are filled using the most frequent value.
- Categorical values are transformed using one-hot encoding.
- Unknown categories are ignored safely during prediction.

### Step 3: Train/test split

The data is split into 80% training and 20% testing data. Stratification helps preserve the target-class proportions in both sets.

### Step 4: Model training

A Random Forest classifier is trained with 250 trees, a maximum depth of 10, balanced class weights and a fixed random seed.

### Step 5: Evaluation

The script reports:
- **Accuracy:** fraction of all predictions that are correct.
- **Precision:** fraction of predicted churn cases that are actual churn cases.
- **Recall:** fraction of actual churn cases the model identifies.
- **F1-score:** harmonic mean of precision and recall.
- **ROC-AUC:** ability to rank churn cases above non-churn cases across thresholds.
- **Confusion matrix:** counts of correct and incorrect predictions by class.

### Step 6: Saving the model

Joblib saves the entire preprocessing and classification pipeline to `churn_model.joblib`. Keeping preprocessing inside the pipeline ensures the same transformations are applied during training and prediction.

## 7. Running the project

Install dependencies:

```bash
pip install -r requirements.txt
```

Train:

```bash
python train_model.py
```

Launch the dashboard:

```bash
streamlit run app.py
```

## 8. Results

The model's metrics are printed when `train_model.py` runs. The originally packaged sample run reported approximately 84.2% accuracy and 0.836 ROC-AUC on its held-out test split.

These values are only illustrative because the supplied data is artificially generated using predefined patterns. They should not be presented as proof that the model will achieve the same performance on real-world data.

## 9. Conclusion

This project demonstrates an end-to-end binary classification workflow, including data preparation, model training, evaluation, serialization and an interactive prediction dashboard. A production-quality churn solution would require representative historical data, careful validation, threshold selection, privacy safeguards and ongoing monitoring.

## 10. Future improvements

- Replace synthetic data with a properly permissioned real dataset.
- Compare Logistic Regression, Decision Tree, Random Forest and Gradient Boosting.
- Use cross-validation and hyperparameter tuning.
- Add feature-importance analysis and explainability tools.
- Tune the classification threshold based on business costs.
- Add data validation, tests and model monitoring.
- Track model versions and retraining dates.

# Model Card

## Model

- Name: Customer Churn Prediction
- Algorithm: Random Forest Classifier
- Task: Binary classification
- Target: `churn` (`1` = churn, `0` = stay)
- Saved artifact: `churn_model.joblib`

## Intended use

Educational demonstration of a basic customer churn classification workflow.

## Not intended for

- Making automated decisions about real customers.
- Customer eligibility, pricing, credit or access decisions.
- Claims about actual churn rates or business performance.
- Use without validation on representative, appropriately collected data.

## Training data

The packaged CSV contains 1,200 synthetic records generated for this project. It does not represent a real company or population.

## Evaluation

The training script prints accuracy, precision, recall, F1-score, ROC-AUC and a confusion matrix on a stratified holdout set. Any metrics from this synthetic dataset are illustrative only.

## Known limitations and risks

- Synthetic data cannot establish real-world predictive performance.
- Artificially encoded patterns can make evaluation results misleadingly optimistic.
- The default 0.5 decision threshold may not suit every business.
- Class imbalance can make accuracy misleading.
- The model may behave unpredictably on values or populations unlike the training data.

## Recommendations before real use

Use representative data collected with an appropriate legal basis, remove unnecessary personal identifiers, check data quality and class balance, evaluate on time-separated data, review false positives and false negatives, choose thresholds with domain experts, monitor drift and document retraining.

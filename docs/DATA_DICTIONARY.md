# Dataset Data Dictionary

File: `customer_churn.csv`

The supplied file contains 1,200 synthetic customer records.

| Column | Type | Description |
|---|---|---|
| `customer_id` | Text | Synthetic unique customer identifier. Excluded from model features. |
| `tenure_months` | Integer | Number of months the customer has used the service (0–72). |
| `monthly_charges` | Decimal | Monthly service charge in the generated sample. |
| `contract_type` | Category | `Month-to-month`, `One year` or `Two year`. |
| `internet_service` | Category | `Fiber optic`, `DSL` or `No`. |
| `tech_support` | Category | Whether technical support is included (`Yes`/`No`). |
| `payment_method` | Category | Payment method used by the customer. |
| `paperless_billing` | Category | Whether paperless billing is enabled (`Yes`/`No`). |
| `senior_citizen` | Integer | `1` = yes; `0` = no. |
| `churn` | Integer | Target: `1` = customer churned; `0` = customer stayed. |

## Important

This is artificially generated demonstration data, not actual customer records. The relationships between input features and churn were created programmatically. Do not interpret them as verified business findings.

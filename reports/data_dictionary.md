# Data Dictionary

## 01_fund_master

| Column        | Type    | Description                          |
| ------------- | ------- | ------------------------------------ |
| amfi_code     | Integer | Unique mutual fund scheme identifier |
| fund_house    | Text    | Asset Management Company             |
| scheme_name   | Text    | Name of mutual fund scheme           |
| category      | Text    | Fund category                        |
| sub_category  | Text    | Fund sub-category                    |
| risk_category | Text    | Risk classification                  |

---

## 02_nav_history

| Column    | Type    | Description       |
| --------- | ------- | ----------------- |
| amfi_code | Integer | Scheme identifier |
| date      | Date    | NAV date          |
| nav       | Float   | Net Asset Value   |

---

## 07_scheme_performance

| Column            | Type  | Description                 |
| ----------------- | ----- | --------------------------- |
| return_1yr_pct    | Float | 1-year return percentage    |
| return_3yr_pct    | Float | 3-year return percentage    |
| return_5yr_pct    | Float | 5-year return percentage    |
| alpha             | Float | Alpha metric                |
| beta              | Float | Beta metric                 |
| sharpe_ratio      | Float | Risk-adjusted return metric |
| expense_ratio_pct | Float | Expense ratio percentage    |

---

## 08_investor_transactions

| Column           | Type  | Description                |
| ---------------- | ----- | -------------------------- |
| investor_id      | Text  | Unique investor identifier |
| transaction_type | Text  | SIP, Lumpsum, Redemption   |
| amount_inr       | Float | Transaction amount         |
| state            | Text  | Investor state             |
| city             | Text  | Investor city              |
| kyc_status       | Text  | Verification status        |

Source:
AMFI India, mfapi.in, Bluestock Capstone Dataset

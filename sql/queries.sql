-- 1. Top 5 Funds by AUM

SELECT
    scheme_name,
    aum_crore
FROM fact_performance
ORDER BY aum_crore DESC
LIMIT 5;

--------------------------------------------------

-- 2. Average NAV per Fund

SELECT
    amfi_code,
    AVG(nav) AS avg_nav
FROM fact_nav
GROUP BY amfi_code;

--------------------------------------------------

-- 3. Total Transactions by State

SELECT
    state,
    COUNT(*) AS total_transactions
FROM fact_transactions
GROUP BY state
ORDER BY total_transactions DESC;

--------------------------------------------------

-- 4. Total Investment Amount by State

SELECT
    state,
    SUM(amount_inr) AS total_amount
FROM fact_transactions
GROUP BY state
ORDER BY total_amount DESC;

--------------------------------------------------

-- 5. Funds with Expense Ratio < 1%

SELECT
    scheme_name,
    expense_ratio_pct
FROM fact_performance
WHERE expense_ratio_pct < 1;

--------------------------------------------------

-- 6. Average 1-Year Return by Category

SELECT
    category,
    AVG(return_1yr_pct)
FROM fact_performance fp
JOIN dim_fund df
ON fp.amfi_code = df.amfi_code
GROUP BY category;

--------------------------------------------------

-- 7. Transaction Type Distribution

SELECT
    transaction_type,
    COUNT(*) AS total
FROM fact_transactions
GROUP BY transaction_type;

--------------------------------------------------

-- 8. Top 5 Fund Houses by AUM

SELECT
    fund_house,
    SUM(aum_crore) AS total_aum
FROM fact_performance
GROUP BY fund_house
ORDER BY total_aum DESC
LIMIT 5;

--------------------------------------------------

-- 9. Average Sharpe Ratio

SELECT
    AVG(sharpe_ratio)
FROM fact_performance;

--------------------------------------------------

-- 10. Average Alpha by Fund House

SELECT
    fund_house,
    AVG(alpha)
FROM fact_performance
GROUP BY fund_house
ORDER BY AVG(alpha) DESC;
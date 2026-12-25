# Bank Term Deposit Analytics (SQL & DuckDB)

Exploratory and behavioral SQL analysis on **45,211 retail and corporate banking records** (Bank Term Deposit dataset) using **DuckDB** to uncover liquidity concentration, deposit conversion drivers, and customer segmentation patterns.

## Key Findings
* **Liquidity Drives Term Deposit Conversion (`NTILE(4)`):** Conversion rates more than double from the lowest balance quartile (**7.24%**) to the highest balance quartile (**16.14%**).
* **Portfolio Concentration:** Management (**27.08%**) and blue-collar (**17.05%**) segments account for over 44% of total bank deposit volume.
* **Education & Conversion:** Clients with tertiary education show the highest term deposit subscription rate (**15.01%**).

## Analytical Queries Included (`practica_sql_kaggle.py`)
1. **High-Net-Worth Filtering (`WHERE`, `ORDER BY`, `LIMIT`)**
2. **Liquidity Concentration by Profession (`GROUP BY`, `HAVING`)**
3. **Conversion Rate by Education Level (`CASE WHEN`)**
4. **Monthly Campaign Seasonality (`GROUP BY`)**
5. **Above-Average Liquidity Benchmarking (Scalar Subqueries)**
6. **Portfolio Share Calculation (CTEs `WITH`)**
7. **Top Depositor per Profession (`ROW_NUMBER() OVER (PARTITION BY ...)`)**
8. **Wealth Quartile Segmentation (`NTILE(4)`)**
9. **Peer-Group Benchmarking (`AVG() OVER (PARTITION BY ...)`)**
10. **Top 3 Call Duration Ranking (`DENSE_RANK()`)**

## Tech Stack
* **SQL Engine:** DuckDB
* **Python:** `duckdb`, `pandas`

## Data Source & Attribution
* **Dataset:** [Bank Term Deposit Predictions (Kaggle)](https://kaggle.com) / [Banking Marketing Dataset (Hugging Face - Andyrasika)](https://huggingface.co/datasets/Andyrasika/banking-marketing)
* **Original Academic Citation:** S. Moro, P. Cortez and P. Rita. *A Data-Driven Approach to Predict the Success of Bank Telemarketing.* Decision Support Systems, Elsevier, 62:22-31, June 2014.
# RetailIQ
Retail analytics and ETL learning project. The bundled 1,500-row dataset is synthetic, not real business data.

## Run locally (Python 3.11 or 3.12)
Open this folder in VS Code and run:
```sh
python -m venv .venv
```
Windows PowerShell: `.venv\Scripts\Activate.ps1` (or use `.venv\Scripts\python.exe` directly).
```sh
pip install -r requirements.txt
streamlit run app.py
```
## Deploy on Streamlit Community Cloud
Create a GitHub repository, upload all files and folders in this project, then visit https://share.streamlit.io/ and create an app from that repository. Select `app.py` as entry point and Python 3.12 if offered. The hosted demo uses in-memory SQLite and needs no credentials. Uploaded data is processed per run and is not persisted by the dashboard.

## ETL and MySQL
Run `python pipeline.py data/sample.csv` to create a local SQLite database and cleaned CSV. For MySQL 8+, create a database called retail and set the DATABASE_URL environment variable to `mysql+pymysql://USER:PASSWORD@localhost:3306/retail` before running the command. Never commit credentials. The ETL replaces the sales table on each run; use a dedicated demo database. Run analytics.sql in your SQL client. The dashboard itself uses SQLite for portable deployment.

## Power BI / Excel
Import cleaned_sales.csv (or the dashboard CSV download) into Power BI Desktop or Excel. Build revenue and profit cards, a monthly line chart and region/category bar charts. No native Power BI file is included.

## Learning guide
- pipeline.py: Pandas CSV ingestion, missing values, duplicates, NumPy infinity handling, SQLAlchemy loading.
- app.py: filters, aggregations, Streamlit, Matplotlib, Seaborn and SQL CTE/window functions.
- analytics.sql: practice SQL independently.
- Try adding missing values and duplicates to a copy of the CSV and inspect the cleaning results.
- Required input columns: order_date, region, category, sales, profit (case insensitive; spaces normalized). Extra columns are retained in CSV output but not loaded into SQL. Currency is unspecified.

## Limitations
Batch ETL, not a scheduled production pipeline. No authentication. Use public or synthetic data only. MySQL is optional and requires your own server. The dashboard does not use Power BI internally.

import sqlite3
import pandas as pd

def generate_summary_from_sql(output_path):
    conn = sqlite3.connect("database/finance.db")

    query = """
        SELECT Category, SUM(Amount) as Total_Amount
        FROM transactions
        GROUP BY Category
    """

    df_summary = pd.read_sql_query(query, conn)

    df_summary.to_csv(output_path, index=False)

    conn.close()

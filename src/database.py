import sqlite3
import os

def initialize_database():
    os.makedirs("database", exist_ok=True)

    conn = sqlite3.connect("database/finance.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS transactions (
            TransactionID TEXT PRIMARY KEY,
            Date TEXT,
            AccountID TEXT,
            Amount REAL,
            Category TEXT,
            Month TEXT
        )
    """)

    conn.commit()
    conn.close()
def insert_data(df):
    conn = sqlite3.connect("database/finance.db")
    cursor = conn.cursor()

    for _, row in df.iterrows():
        try:
            cursor.execute("""
                INSERT INTO transactions 
                (TransactionID, Date, AccountID, Amount, Category, Month)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (
                row["TransactionID"],
                row["Date"],
                row["AccountID"],
                row["Amount"],
                row["Category"],
                row["Month"]
            ))
        except sqlite3.IntegrityError:
            # Duplicate detected
            pass

    conn.commit()
    conn.close()

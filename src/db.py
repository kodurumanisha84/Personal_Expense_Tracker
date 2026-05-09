import sqlite3
import pandas as pd
import os

# Create database folder automatically
os.makedirs("database", exist_ok=True)

DB_NAME = "database/expenses.db"

def create_table():

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS expenses (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        date TEXT,
        amount REAL,
        category TEXT,
        payment_method TEXT,
        description TEXT
    )
    """)

    conn.commit()
    conn.close()

def add_expense(date, amount, category, payment_method, description):

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO expenses
    (date, amount, category, payment_method, description)
    VALUES (?, ?, ?, ?, ?)
    """, (date, amount, category, payment_method, description))

    conn.commit()
    conn.close()

def load_data():

    conn = sqlite3.connect(DB_NAME)

    query = "SELECT * FROM expenses"

    df = pd.read_sql(query, conn)

    conn.close()

    return df

def delete_expense(expense_id):

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM expenses WHERE id = ?",
        (expense_id,)
    )

    conn.commit()
    conn.close()
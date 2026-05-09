import pandas as pd

def process_data(df):

    if df.empty:
        return df

    df["date"] = pd.to_datetime(df["date"])

    df["Month"] = df["date"].dt.strftime("%Y-%m")

    return df

def total_spending(df):

    return round(df["amount"].sum(), 2)

def highest_category(df):

    if df.empty:
        return "No Data"

    return df.groupby("category")["amount"].sum().idxmax()

def monthly_spending(df):

    return df.groupby("Month")["amount"].sum()

def category_spending(df):

    return df.groupby("category")["amount"].sum()

def payment_method_analysis(df):

    return df.groupby("payment_method")["amount"].sum()

def average_daily_spending(df):

    daily = df.groupby("date")["amount"].sum()

    return round(daily.mean(), 2)
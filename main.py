import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta
import random
import os

# Create folders
folders = ["data", "outputs", "images", "reports"]

for folder in folders:
    os.makedirs(folder, exist_ok=True)

# -------------------------------
# Generate Synthetic Expense Data
# -------------------------------

categories = [
    "Food",
    "Transport",
    "Shopping",
    "Bills",
    "Entertainment",
    "Healthcare",
    "Education"
]

payment_methods = [
    "Cash",
    "UPI",
    "Credit Card",
    "Debit Card"
]

descriptions = [
    "Restaurant",
    "Bus Fare",
    "Amazon Purchase",
    "Electricity Bill",
    "Movie Ticket",
    "Medical Store",
    "Online Course"
]

data = []

start_date = datetime(2025, 1, 1)

for i in range(300):

    date = start_date + timedelta(days=random.randint(0, 180))

    category = random.choice(categories)

    amount = round(random.uniform(100, 5000), 2)

    payment = random.choice(payment_methods)

    description = random.choice(descriptions)

    data.append([
        date.strftime("%Y-%m-%d"),
        category,
        amount,
        payment,
        description
    ])

df = pd.DataFrame(data, columns=[
    "Date",
    "Category",
    "Amount",
    "Payment_Method",
    "Description"
])

# Save dataset
df.to_csv("data/expenses.csv", index=False)

print("Dataset Created Successfully")

# -------------------------------
# Load Dataset
# -------------------------------

df = pd.read_csv("data/expenses.csv")

# -------------------------------
# Data Cleaning
# -------------------------------

df.drop_duplicates(inplace=True)

df.dropna(inplace=True)

df["Date"] = pd.to_datetime(df["Date"])

df["Month"] = df["Date"].dt.to_period("M")

# -------------------------------
# Analysis
# -------------------------------

# Category-wise Spending
category_analysis = df.groupby("Category")["Amount"].sum()

# Monthly Spending
monthly_analysis = df.groupby("Month")["Amount"].sum()

# Payment Method Analysis
payment_analysis = df.groupby("Payment_Method")["Amount"].sum()

# Highest Spending Category
highest_category = category_analysis.idxmax()

# Average Daily Spending
daily_spending = df.groupby("Date")["Amount"].sum()

average_daily_spending = daily_spending.mean()

# Total Spending
total_spending = df["Amount"].sum()

# -------------------------------
# Print Insights
# -------------------------------

print("\n----- Expense Summary -----")

print(f"Total Spending: ₹{total_spending:.2f}")

print(f"Highest Spending Category: {highest_category}")

print(f"Average Daily Spending: ₹{average_daily_spending:.2f}")

# -------------------------------
# Visualization
# -------------------------------

sns.set_style("whitegrid")

# Category-wise Bar Chart
plt.figure(figsize=(10, 6))

category_analysis.plot(kind="bar")

plt.title("Category-wise Spending")

plt.ylabel("Amount")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("images/category_spending.png")

plt.close()

# Monthly Spending Line Chart
plt.figure(figsize=(10, 6))

monthly_analysis.plot(kind="line", marker="o")

plt.title("Monthly Spending Trend")

plt.ylabel("Amount")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("images/monthly_trend.png")

plt.close()

# Payment Method Pie Chart
plt.figure(figsize=(8, 8))

payment_analysis.plot(kind="pie", autopct="%1.1f%%")

plt.title("Payment Method Analysis")

plt.ylabel("")

plt.tight_layout()

plt.savefig("images/payment_method.png")

plt.close()

# Daily Spending Trend
plt.figure(figsize=(12, 6))

daily_spending.plot()

plt.title("Daily Spending Trend")

plt.ylabel("Amount")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("images/daily_spending.png")

plt.close()

print("\nCharts Saved Successfully")

# -------------------------------
# Export Report
# -------------------------------

summary = pd.DataFrame({
    "Metric": [
        "Total Spending",
        "Highest Spending Category",
        "Average Daily Spending"
    ],
    "Value": [
        total_spending,
        highest_category,
        average_daily_spending
    ]
})

summary.to_csv("reports/expense_summary.csv", index=False)

print("\nReport Generated Successfully")
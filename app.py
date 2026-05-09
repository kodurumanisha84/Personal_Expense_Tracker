import streamlit as st
import pandas as pd
from datetime import date
import sqlite3
import os
import plotly.express as px

# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="ExpenseFlow AI",
    page_icon="💸",
    layout="wide"
)

# =====================================================
# CUSTOM CSS
# =====================================================

st.markdown("""
<style>

.metric-card {
    background: linear-gradient(135deg, #00C9A7, #00E4A0);
    padding: 20px;
    border-radius: 18px;
    text-align: center;
    margin-bottom: 20px;
    box-shadow: 0px 4px 15px rgba(0,0,0,0.25);
}

.metric-title {
    font-size: 18px;
    font-weight: 600;
    color: white;
    margin-bottom: 10px;
}

.metric-value {
    font-size: 42px;
    font-weight: bold;
    color: white;
}

body {
    background-color: #0E1117;
}

.main {
    background-color: #0E1117;
    color: white;
}

h1, h2, h3 {
    color: #00FFD1;
}

.stMetric {
    background-color: #1E1E1E;
    padding: 15px;
    border-radius: 15px;
}

div.stButton > button {
    background-color: #00FFD1;
    color: black;
    border-radius: 10px;
    height: 50px;
    font-size: 18px;
    font-weight: bold;
}

section[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #1E3A5F,
        #2B5876,
        #4E4376
    );
    color: white;
}

section[data-testid="stSidebar"] * {
    color: white !important;
}

section[data-testid="stSidebar"] .stRadio label {
    font-size: 18px;
    font-weight: 500;
}

section[data-testid="stSidebar"] .stRadio div {
    padding: 6px;
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)

# =====================================================
# DATABASE SETUP
# =====================================================

os.makedirs("database", exist_ok=True)

DB_NAME = "database/expenses.db"

conn = sqlite3.connect(DB_NAME)

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS expenses (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    date TEXT,
    amount REAL,
    category TEXT,
    payment_method TEXT,
    description TEXT,

    UNIQUE(
        date,
        amount,
        category,
        payment_method,
        description
    )
)
""")

conn.commit()

# =====================================================
# SIDEBAR
# =====================================================

st.sidebar.title("💸 ExpenseFlow AI")

menu = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Add Expense",
        "Delete Expense",
        "Analytics",
        "Reports"
    ]
)

# =====================================================
# LOAD DATA
# =====================================================

query = """
SELECT DISTINCT *
FROM expenses
ORDER BY date DESC
"""

df = pd.read_sql(query, conn)

if not df.empty:

    df["date"] = pd.to_datetime(df["date"])

    df["Month"] = df["date"].dt.strftime("%Y-%m")

# =====================================================
# DASHBOARD
# =====================================================

if menu == "Dashboard":

    st.title("💸 Smart Expense Dashboard")

    if df.empty:

        st.warning("No expense data found.")

    else:

        total_spending = round(df["amount"].sum(), 2)

        highest_category = (
            df.groupby("category")["amount"]
            .sum()
            .idxmax()
        )

        avg_daily = round(
            df.groupby("date")["amount"]
            .sum()
            .mean(),
            2
        )

        # =============================================
        # KPI CARDS
        # =============================================

        c1, c2, c3 = st.columns(3)

        with c1:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-title">
                    💰 Total Spending
                </div>
                <div class="metric-value">
                    ₹{total_spending}
                </div>
            </div>
            """, unsafe_allow_html=True)

        with c2:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-title">
                    🔥 Highest Category
                </div>
                <div class="metric-value">
                    {highest_category}
                </div>
            </div>
            """, unsafe_allow_html=True)

        with c3:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-title">
                    📈 Avg Daily Spend
                </div>
                <div class="metric-value">
                    ₹{avg_daily}
                </div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("---")

        # =============================================
        # CATEGORY CHART
        # =============================================

        category_data = (
            df.groupby("category")["amount"]
            .sum()
            .reset_index()
        )

        fig1 = px.bar(
            category_data,
            x="category",
            y="amount",
            color="category",
            title="Category-wise Spending",
            text_auto=True
        )

        fig1.update_layout(template="plotly_dark")

        # =============================================
        # PAYMENT CHART
        # =============================================

        payment_data = (
            df.groupby("payment_method")["amount"]
            .sum()
            .reset_index()
        )

        fig2 = px.pie(
            payment_data,
            names="payment_method",
            values="amount",
            title="Payment Method Analysis",
            hole=0.5
        )

        fig2.update_layout(template="plotly_dark")

        # =============================================
        # MONTHLY CHART
        # =============================================

        monthly_data = (
            df.groupby("Month")["amount"]
            .sum()
            .reset_index()
        )

        fig3 = px.line(
            monthly_data,
            x="Month",
            y="amount",
            markers=True,
            title="Monthly Spending Trend"
        )

        fig3.update_layout(template="plotly_dark")

        # =============================================
        # DAILY CHART
        # =============================================

        daily_data = (
            df.groupby("date")["amount"]
            .sum()
            .reset_index()
        )

        fig4 = px.area(
            daily_data,
            x="date",
            y="amount",
            title="Daily Expense Trend"
        )

        fig4.update_layout(template="plotly_dark")

        # =============================================
        # DISPLAY CHARTS
        # =============================================

        col1, col2 = st.columns(2)

        with col1:
            st.plotly_chart(
                fig1,
                use_container_width=True
            )

        with col2:
            st.plotly_chart(
                fig2,
                use_container_width=True
            )

        st.plotly_chart(
            fig3,
            use_container_width=True
        )

        st.plotly_chart(
            fig4,
            use_container_width=True
        )

        # =============================================
        # TABLE
        # =============================================

        st.subheader("📋 Recent Transactions")

        clean_df = df.drop_duplicates()

        st.dataframe(
            clean_df.sort_values(
                by="date",
                ascending=False
            ),
            use_container_width=True
        )

# =====================================================
# ADD EXPENSE
# =====================================================

elif menu == "Add Expense":

    st.title("➕ Add New Expense")

    st.markdown("### Enter your daily expense details")

    expense_date = st.date_input(
        "Date",
        value=date.today()
    )

    amount = st.number_input(
        "Amount",
        min_value=1.0,
        format="%.2f"
    )

    category = st.selectbox(
        "Category",
        [
            "Food",
            "Transport",
            "Shopping",
            "Bills",
            "Entertainment",
            "Healthcare",
            "Education",
            "Travel",
            "Other"
        ]
    )

    payment_method = st.selectbox(
        "Payment Method",
        [
            "UPI",
            "Cash",
            "Credit Card",
            "Debit Card"
        ]
    )

    description = st.text_area(
        "Description"
    )

    if st.button("➕ Add Expense"):

        try:

            cursor.execute("""
            INSERT OR IGNORE INTO expenses
            (
                date,
                amount,
                category,
                payment_method,
                description
            )
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                str(expense_date),
                amount,
                category,
                payment_method,
                description
            ))

            conn.commit()

            st.success("✅ Expense Added Successfully!")

            st.balloons()

            st.info(
                "You can immediately add another expense below."
            )

        except Exception as e:

            st.error(f"Error: {e}")
# =====================================================
# DELETE EXPENSE
# =====================================================

elif menu == "Delete Expense":

    st.title("🗑 Delete Expense")

    if df.empty:

        st.warning("No expenses found.")

    else:

        st.subheader("📋 Existing Expenses")

        display_df = df.sort_values(
            by="date",
            ascending=False
        )

        st.dataframe(
            display_df,
            use_container_width=True
        )

        expense_id = st.number_input(
            "Enter Expense ID to Delete",
            min_value=1,
            step=1
        )

        if st.button("🗑 Delete Selected Expense"):

            cursor.execute(
                "DELETE FROM expenses WHERE id = ?",
                (expense_id,)
            )

            conn.commit()

            st.success(
                f"✅ Expense ID {expense_id} Deleted Successfully!"
            )

            st.balloons()
# =====================================================
# ANALYTICS
# =====================================================

elif menu == "Analytics":

    st.title("📊 Expense Analytics")

    if df.empty:

        st.warning("No expense data available.")

    else:

        st.subheader("Category-wise Analysis")

        category_analysis = (
            df.groupby("category")["amount"]
            .sum()
            .reset_index()
        )

        st.dataframe(
            category_analysis,
            use_container_width=True
        )

        st.subheader("Monthly Analysis")

        monthly_analysis = (
            df.groupby("Month")["amount"]
            .sum()
            .reset_index()
        )

        st.dataframe(
            monthly_analysis,
            use_container_width=True
        )

        st.subheader("Payment Method Analysis")

        payment_analysis = (
            df.groupby("payment_method")["amount"]
            .sum()
            .reset_index()
        )

        st.dataframe(
            payment_analysis,
            use_container_width=True
        )

# =====================================================
# REPORTS
# =====================================================

elif menu == "Reports":

    st.title("📁 Download Reports")

    if df.empty:

        st.warning("No reports available.")

    else:

        report_df = df.drop_duplicates()

        csv = report_df.to_csv(index=False)

        st.download_button(
            label="⬇ Download Expense Report",
            data=csv,
            file_name="expense_report.csv",
            mime="text/csv"
        )

        st.success("✅ Report Ready")

# =====================================================
# CLOSE CONNECTION
# =====================================================

conn.close()
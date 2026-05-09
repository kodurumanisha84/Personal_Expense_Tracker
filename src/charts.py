import plotly.express as px

def category_chart(data):

    fig = px.bar(
        data,
        x=data.index,
        y=data.values,
        title="Category-wise Spending",
        text_auto=True
    )

    fig.update_layout(template="plotly_dark")

    return fig

def monthly_chart(data):

    fig = px.line(
        x=data.index,
        y=data.values,
        title="Monthly Spending Trend",
        markers=True
    )

    fig.update_layout(template="plotly_dark")

    return fig

def payment_chart(data):

    fig = px.pie(
        names=data.index,
        values=data.values,
        title="Payment Method Analysis",
        hole=0.5
    )

    fig.update_layout(template="plotly_dark")

    return fig

def daily_chart(df):

    daily = df.groupby("date")["amount"].sum()

    fig = px.area(
        x=daily.index,
        y=daily.values,
        title="Daily Expense Trend"
    )

    fig.update_layout(template="plotly_dark")

    return fig
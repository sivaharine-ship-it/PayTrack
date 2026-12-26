
import streamlit as st
import pandas as pd

from database.db_operations import get_transactions

from utilities.visualization import (
    category_spending_chart,
    monthly_spending_chart,
    payment_mode_chart
)


def show_overview(user_id):

    st.title("Financial Overview")
    st.caption(
        "Monitor your digital payment behaviour and spending patterns."
    )

    # Fetch user transactions
    transactions = get_transactions(user_id)

    if not transactions:
        st.info(
            "No transactions available. "
            "Add your first transaction to view analytics."
        )
        return

    # Convert database records into DataFrame
    data = pd.DataFrame(
        transactions,
        columns=[
            "transaction_id",
            "user_id",
            "amount",
            "category",
            "payment_mode",
            "transaction_date"
        ]
    )

    # Data preprocessing
    data["amount"] = pd.to_numeric(
        data["amount"], errors="coerce"
    )

    data["transaction_date"] = pd.to_datetime(
        data["transaction_date"], errors="coerce"
    )

    data = data.dropna(subset=["amount"]).copy()

    if data.empty:
        st.info("No valid transaction data available.")
        return

    data["category"] = data["category"].fillna("Unknown")
    data["payment_mode"] = data["payment_mode"].fillna("Unknown")

    # Prepare month column for monthly chart
    data["month"] = (
        data["transaction_date"]
        .dt.to_period("M")
        .astype("string")
    )

    # Financial Summary
    total_spending = data["amount"].sum()
    total_transactions = len(data)
    average_spending = data["amount"].mean()
    highest_transaction = data["amount"].max()

    st.markdown("### Financial Summary")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Spending",
        f"₹{total_spending:,.2f}"
    )

    col2.metric(
        "Transactions",
        f"{total_transactions:,}"
    )

    col3.metric(
        "Average Spending",
        f"₹{average_spending:,.2f}"
    )

    col4.metric(
        "Highest Transaction",
        f"₹{highest_transaction:,.2f}"
    )

    st.divider()

    # Category and Payment Analysis
    left, right = st.columns(2, gap="large")

    with left:
        st.markdown("### Category-wise Spending")

        category_chart = category_spending_chart(data)

        if category_chart is not None:
            st.plotly_chart(
                category_chart,
                width="stretch"
            )
        else:
            st.info("Category analysis is unavailable.")

    with right:
        st.markdown("### Payment Mode Analysis")

        payment_chart = payment_mode_chart(data)

        if payment_chart is not None:
            st.plotly_chart(
                payment_chart,
                width="stretch"
            )
        else:
            st.info("Payment mode analysis is unavailable.")

    st.divider()

    # Monthly Spending Trend
    st.markdown("### Monthly Spending Trend")

    monthly_data = data.dropna(
        subset=["transaction_date"]
    ).copy()

    if not monthly_data.empty:

        monthly_chart = monthly_spending_chart(monthly_data)

        if monthly_chart is not None:
            st.plotly_chart(
                monthly_chart,
                width="stretch"
            )
        else:
            st.info("Monthly spending chart is unavailable.")

    else:
        st.info(
            "Monthly trend is unavailable because "
            "transaction dates are missing."
        )

    st.divider()

    # Recent Transactions
    st.markdown("### Recent Transactions")

    recent_data = data.head(8).copy()

    recent_data["amount"] = recent_data["amount"].apply(
        lambda value: f"₹{value:,.2f}"
    )

    recent_data["transaction_date"] = (
        recent_data["transaction_date"]
        .dt.strftime("%d-%m-%Y")
    )

    recent_data = recent_data.rename(
        columns={
            "transaction_id": "Transaction ID",
            "amount": "Amount",
            "category": "Category",
            "payment_mode": "Payment Mode",
            "transaction_date": "Transaction Date"
        }
    )

    st.dataframe(
        recent_data[
            [
                "Transaction ID",
                "Amount",
                "Category",
                "Payment Mode",
                "Transaction Date"
            ]
        ],
        width="stretch",
        hide_index=True
    )

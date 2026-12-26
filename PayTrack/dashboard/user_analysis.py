
import streamlit as st
import pandas as pd
import plotly.express as px

from database.db_operations import get_transactions


COLORS = [
    "#635BFF",
    "#A855F7",
    "#3288FF",
    "#20D6A2",
    "#F59E0B",
    "#EC4899"
]


def show_user_analysis(user_id):

    st.title("User Spending Analysis")
    st.caption("Analyse your digital payment behaviour and spending patterns.")

    transactions = get_transactions(user_id)

    if not transactions:
        st.info("Add transactions to view spending analysis.")
        return

    data = pd.DataFrame(
        transactions,
        columns=[
            "Transaction ID",
            "User ID",
            "Amount",
            "Category",
            "Payment Mode",
            "Transaction Date"
        ]
    )

    data["Amount"] = pd.to_numeric(
        data["Amount"], errors="coerce"
    )

    data = data.dropna(subset=["Amount"])

    if data.empty:
        st.info("No valid transaction data available.")
        return

    # Spending Summary
    total_spending = data["Amount"].sum()
    average_spending = data["Amount"].mean()
    total_transactions = len(data)

    st.markdown("### Spending Summary")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Spending", f"₹{total_spending:,.2f}")
    col2.metric("Total Transactions", total_transactions)
    col3.metric("Average Transaction", f"₹{average_spending:,.2f}")

    st.divider()

    # Category Analysis
    st.markdown("### Category-wise Spending")

    category_data = (
        data.groupby("Category")["Amount"]
        .sum()
        .reset_index()
        .sort_values("Amount", ascending=False)
    )

    left, right = st.columns(2, gap="large")

    with left:

        category_chart = px.pie(
            category_data,
            names="Category",
            values="Amount",
            hole=0.60,
            color_discrete_sequence=COLORS
        )

        category_chart.update_traces(
            textposition="inside",
            textinfo="percent"
        )

        category_chart.update_layout(
            height=350,
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_color="#F5F7FF",
            margin=dict(t=20, b=20)
        )

        st.plotly_chart(
            category_chart,
            use_container_width=True
        )

    with right:

        st.markdown("#### Category Spending Details")

        display_category = category_data.copy()

        display_category["Amount"] = (
            display_category["Amount"].apply(
                lambda value: f"₹{value:,.2f}"
            )
        )

        st.dataframe(
            display_category,
            use_container_width=True,
            hide_index=True
        )

    st.divider()

    # Payment Method Analysis
    st.markdown("### Payment Method Analysis")

    payment_data = (
        data.groupby("Payment Mode")["Amount"]
        .sum()
        .reset_index()
        .sort_values("Amount", ascending=False)
    )

    payment_chart = px.bar(
        payment_data,
        x="Payment Mode",
        y="Amount",
        color="Amount",
        color_continuous_scale=[
            "#273B75",
            "#635BFF",
            "#A855F7"
        ],
        text_auto=".2s"
    )

    payment_chart.update_layout(
        height=350,
        coloraxis_showscale=False,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font_color="#F5F7FF",
        xaxis_title="Payment Method",
        yaxis_title="Amount (₹)"
    )

    st.plotly_chart(
        payment_chart,
        use_container_width=True
    )

    st.divider()

    # Top Spending Categories
    st.markdown("### Top Spending Categories")

    top_categories = category_data.head(5).copy()

    ranking_chart = px.bar(
        top_categories,
        x="Amount",
        y="Category",
        orientation="h",
        color="Amount",
        color_continuous_scale=[
            "#273B75",
            "#635BFF",
            "#C084FC"
        ],
        text_auto=".2s"
    )

    ranking_chart.update_layout(
        height=320,
        coloraxis_showscale=False,
        yaxis=dict(autorange="reversed"),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font_color="#F5F7FF",
        xaxis_title="Spending (₹)",
        yaxis_title=""
    )

    st.plotly_chart(
        ranking_chart,
        use_container_width=True
    )

    st.divider()

    # Financial Insight
    highest_category = category_data.iloc[0]

    st.markdown("### Spending Insight")

    st.info(
        f"Your highest spending category is "
        f"{highest_category['Category']} with "
        f"₹{highest_category['Amount']:,.2f}."
    )

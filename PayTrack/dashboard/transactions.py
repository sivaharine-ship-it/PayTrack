
import streamlit as st
import pandas as pd

from database.db_operations import (
    add_transaction,
    get_transactions,
    delete_transaction
)


def show_transactions(user_id):

    st.title("Transaction Management")
    st.caption("Add, view and manage your digital payment records.")

    # Add Transaction
    st.markdown("### Add New Transaction")

    with st.container(border=True):

        with st.form("transaction_form"):

            col1, col2 = st.columns(2)

            with col1:
                amount = st.number_input(
                    "Transaction Amount (₹)",
                    min_value=1.0,
                    step=100.0
                )

                category = st.selectbox(
                    "Category",
                    [
                        "Food", "Shopping", "Transport",
                        "Bills", "Entertainment",
                        "Healthcare", "Education", "Other"
                    ]
                )

            with col2:
                payment_mode = st.selectbox(
                    "Payment Method",
                    [
                        "UPI", "Debit Card", "Credit Card",
                        "Net Banking", "Cash"
                    ]
                )

                transaction_date = st.date_input(
                    "Transaction Date"
                )

            submitted = st.form_submit_button(
                "＋ Save Transaction",
                use_container_width=True
            )

            if submitted:

                success = add_transaction(
                    user_id,
                    amount,
                    category,
                    payment_mode,
                    transaction_date.isoformat()
                )

                if success:
                    st.success("Transaction saved successfully!")
                    st.rerun()

                else:
                    st.error("Unable to save transaction.")

    st.divider()

    # Transaction History
    st.markdown("### Transaction History")

    transactions = get_transactions(user_id)

    if not transactions:
        st.info("No transactions available.")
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

    data["Amount"] = pd.to_numeric(data["Amount"], errors="coerce")

    # Filters
    col1, col2, col3 = st.columns(3)

    with col1:
        search = st.text_input(
            "Search Category",
            placeholder="Search..."
        )

    with col2:
        categories = ["All"] + sorted(
            data["Category"].dropna().unique().tolist()
        )

        selected_category = st.selectbox(
            "Filter Category",
            categories
        )

    with col3:
        payment_modes = ["All"] + sorted(
            data["Payment Mode"].dropna().unique().tolist()
        )

        selected_payment = st.selectbox(
            "Filter Payment Mode",
            payment_modes
        )

    filtered_data = data.copy()

    if search:
        filtered_data = filtered_data[
            filtered_data["Category"].str.contains(
                search,
                case=False,
                na=False
            )
        ]

    if selected_category != "All":
        filtered_data = filtered_data[
            filtered_data["Category"] == selected_category
        ]

    if selected_payment != "All":
        filtered_data = filtered_data[
            filtered_data["Payment Mode"] == selected_payment
        ]

    # Summary
    col1, col2 = st.columns(2)

    col1.metric(
        "Filtered Transactions",
        len(filtered_data)
    )

    col2.metric(
        "Total Amount",
        f"₹{filtered_data['Amount'].sum():,.2f}"
    )

    # Transaction Table
    st.dataframe(
        filtered_data[
            [
                "Transaction ID",
                "Amount",
                "Category",
                "Payment Mode",
                "Transaction Date"
            ]
        ],
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # Delete Transaction
    st.markdown("### Delete Transaction")

    transaction_ids = filtered_data[
        "Transaction ID"
    ].tolist()

    if transaction_ids:

        selected_id = st.selectbox(
            "Select Transaction ID",
            transaction_ids
        )

        if st.button("Delete Selected Transaction"):

            deleted = delete_transaction(
                selected_id,
                user_id
            )

            if deleted:
                st.success("Transaction deleted successfully!")
                st.rerun()

            else:
                st.error("Unable to delete transaction.")

    else:
        st.info("No matching transactions found.")

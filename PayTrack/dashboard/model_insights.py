
import streamlit as st
import pandas as pd
import plotly.express as px

from database.db_operations import get_transactions
from models.clustering_model import perform_clustering
from models.anomaly_detection import detect_anomalies
from models.spending_prediction import predict_spending


def show_model_insights(user_id):

    st.title("Machine Learning Insights")
    st.caption("Intelligent analysis of digital payment behaviour.")

    transactions = get_transactions(user_id)

    if len(transactions) < 3:
        st.warning("At least 3 transactions are required for ML analysis.")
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

    data["Transaction Date"] = pd.to_datetime(
        data["Transaction Date"], errors="coerce"
    )

    data = data.dropna(subset=["Amount"])

    st.markdown("### Model Status")

    c1, c2, c3 = st.columns(3)

    c1.metric("K-Means", "Clustering")
    c2.metric("Isolation Forest", "Detection")
    c3.metric("Linear Regression", "Prediction")

    st.divider()

    # K-Means Clustering
    st.markdown("### 1. Spending Behaviour Clustering")

    try:

        cluster_data = perform_clustering(data.copy())

        if cluster_data is None:

            st.info("More varied transaction amounts are required.")

        else:

            cluster_data["Cluster"] = (
                cluster_data["spending_cluster"].astype(str)
            )

            cluster_summary = (
                cluster_data.groupby("Cluster")["Amount"]
                .agg(["count", "mean", "sum"])
                .reset_index()
            )

            cluster_summary.columns = [
                "Cluster",
                "Transactions",
                "Average Spending",
                "Total Spending"
            ]

            chart = px.scatter(
                cluster_data,
                x="Transaction ID",
                y="Amount",
                color="Cluster",
                color_discrete_sequence=[
                    "#635BFF", "#A855F7", "#20D6A2"
                ],
                title="K-Means Transaction Clusters"
            )

            chart.update_layout(
                height=370,
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font_color="#F5F7FF",
                xaxis_title="Transaction ID",
                yaxis_title="Amount (₹)"
            )

            st.plotly_chart(
                chart,
                use_container_width=True
            )

            st.dataframe(
                cluster_summary,
                use_container_width=True,
                hide_index=True
            )

    except Exception as error:
        st.error(f"Clustering error: {error}")

    st.divider()

    # Isolation Forest
    st.markdown("### 2. Unusual Transaction Detection")

    if len(data) < 10:

        st.info(
            "At least 10 transactions are required for "
            "the current anomaly detection implementation."
        )

    else:

        try:

            anomaly_data = detect_anomalies(data.copy())

            if anomaly_data is None:

                st.info("Insufficient variation for anomaly detection.")

            else:

                unusual = anomaly_data[
                    anomaly_data["anomaly_status"] == "Unusual"
                ]

                normal = anomaly_data[
                    anomaly_data["anomaly_status"] == "Normal"
                ]

                c1, c2 = st.columns(2)

                c1.metric("Normal Transactions", len(normal))
                c2.metric("Unusual Transactions", len(unusual))

                st.dataframe(
                    anomaly_data[
                        [
                            "Transaction ID",
                            "Amount",
                            "Category",
                            "Payment Mode",
                            "anomaly_status"
                        ]
                    ],
                    use_container_width=True,
                    hide_index=True
                )

                if not unusual.empty:
                    st.warning(
                        "Unusual transactions detected. "
                        "Please review the flagged records."
                    )
                else:
                    st.success("No unusual transactions detected.")

        except Exception as error:
            st.error(f"Anomaly detection error: {error}")

    st.divider()

    # Linear Regression
    st.markdown("### 3. Future Spending Prediction")

    try:

        prediction = predict_spending(data.copy())

        if prediction is None:

            st.info(
                "At least two months of transaction history "
                "are required for prediction."
            )

        else:

            st.metric(
                "Predicted Next Month Spending",
                f"₹{prediction:,.2f}"
            )

            st.caption(
                "Estimated using Linear Regression based on "
                "historical monthly spending."
            )

    except Exception as error:
        st.error(f"Prediction error: {error}")

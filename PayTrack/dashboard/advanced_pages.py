"""Additional PayTrack pages for analytics, ML, budgeting, assistant and exports."""
import sqlite3
from datetime import date
from io import BytesIO

import pandas as pd
import plotly.express as px
import streamlit as st

from database.db_connection import get_connection
from database.db_operations import get_transactions
from models.anomaly_detection import detect_anomalies
from models.clustering_model import perform_clustering
from models.spending_prediction import predict_spending


def _transactions(user_id):
    rows = get_transactions(user_id)
    df = pd.DataFrame(rows, columns=[
        "Transaction ID", "User ID", "Amount", "Category",
        "Payment Mode", "Transaction Date"
    ])
    if df.empty:
        return df
    df["Amount"] = pd.to_numeric(df["Amount"], errors="coerce")
    df["Transaction Date"] = pd.to_datetime(df["Transaction Date"], errors="coerce")
    df = df.dropna(subset=["Amount"]).copy()
    df["Category"] = df["Category"].fillna("Unknown")
    df["Payment Mode"] = df["Payment Mode"].fillna("Unknown")
    return df


def _empty_message(df):
    if df.empty:
        st.info("No transactions found yet. Add transactions from the Transactions page to unlock this feature.")
        return True
    return False


def show_spending_analytics(user_id):
    st.title("Spending Analytics")
    st.caption("Explore spending trends, categories and payment methods.")
    df = _transactions(user_id)
    if _empty_message(df):
        return
    valid_dates = df.dropna(subset=["Transaction Date"]).copy()
    c1, c2, c3 = st.columns(3)
    c1.metric("Total Spent", f"₹{df['Amount'].sum():,.2f}")
    c2.metric("Daily Average", f"₹{df['Amount'].sum()/max(1, valid_dates['Transaction Date'].dt.date.nunique()):,.2f}")
    c3.metric("Largest Transaction", f"₹{df['Amount'].max():,.2f}")
    left, right = st.columns(2)
    with left:
        st.markdown("#### Category breakdown")
        cat = df.groupby("Category", as_index=False)["Amount"].sum().sort_values("Amount", ascending=False)
        fig = px.pie(cat, names="Category", values="Amount", hole=.58)
        fig.update_layout(height=360, paper_bgcolor="rgba(0,0,0,0)", font_color="white")
        st.plotly_chart(fig, use_container_width=True)
    with right:
        st.markdown("#### Payment method")
        mode = df.groupby("Payment Mode", as_index=False)["Amount"].sum()
        fig = px.bar(mode, x="Payment Mode", y="Amount", color="Payment Mode")
        fig.update_layout(height=360, paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", font_color="white", showlegend=False)
        st.plotly_chart(fig, use_container_width=True)
    if not valid_dates.empty:
        valid_dates["Month"] = valid_dates["Transaction Date"].dt.to_period("M").astype(str)
        monthly = valid_dates.groupby("Month", as_index=False)["Amount"].sum()
        fig = px.line(monthly, x="Month", y="Amount", markers=True, title="Monthly spending trend")
        fig.update_layout(height=360, paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", font_color="white")
        st.plotly_chart(fig, use_container_width=True)
    st.dataframe(cat.rename(columns={"Amount": "Total Spent (₹)"}), use_container_width=True, hide_index=True)


def show_ml_predictions(user_id):
    st.title("ML Predictions")
    st.caption("Forecast future spending using the transaction history saved in your account.")
    df = _transactions(user_id)
    if _empty_message(df):
        return
    model_df = df.rename(columns={"Amount": "Amount", "Transaction Date": "Transaction Date"})
    try:
        prediction = predict_spending(model_df.copy())
        if prediction is None:
            st.warning("A spending forecast needs at least two different months of transaction history.")
        else:
            st.metric("Estimated spending for next month", f"₹{prediction:,.2f}")
            st.caption("Model: Linear Regression. This is an estimate based on historical monthly totals, not a guarantee.")
    except Exception as exc:
        st.error(f"Prediction could not be calculated: {exc}")
    try:
        clustered = perform_clustering(model_df.copy())
        st.markdown("### Spending clusters")
        if clustered is None:
            st.info("Clustering needs at least three transactions with varied amounts.")
        else:
            clustered["Cluster"] = clustered["spending_cluster"].astype(str)
            fig = px.scatter(clustered, x="Transaction ID", y="Amount", color="Cluster", title="K-Means transaction groups")
            fig.update_layout(height=350, paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", font_color="white")
            st.plotly_chart(fig, use_container_width=True)
    except Exception as exc:
        st.error(f"Clustering could not be calculated: {exc}")


def show_anomaly_detection(user_id):
    st.title("Anomaly Detection")
    st.caption("Flag transactions that look unusual compared with your own transaction amounts.")
    df = _transactions(user_id)
    if _empty_message(df):
        return
    try:
        result = detect_anomalies(df.copy())
        if result is None:
            st.warning("At least 10 valid transactions with some amount variation are required by the current Isolation Forest model.")
            return
        unusual = result[result["anomaly_status"] == "Unusual"]
        a, b = st.columns(2)
        a.metric("Transactions reviewed", len(result))
        b.metric("Flagged for review", len(unusual))
        st.dataframe(result[["Transaction ID", "Amount", "Category", "Payment Mode", "Transaction Date", "anomaly_status"]], use_container_width=True, hide_index=True)
        if unusual.empty:
            st.success("No unusual transactions were flagged.")
        else:
            st.warning("These records are statistical flags only. Review them; a flag does not prove fraud.")
    except Exception as exc:
        st.error(f"Anomaly analysis failed: {exc}")


def show_user_behaviour(user_id):
    st.title("User Behaviour Analysis")
    st.caption("Understand when, how and where your spending happens.")
    df = _transactions(user_id)
    if _empty_message(df):
        return
    dated = df.dropna(subset=["Transaction Date"]).copy()
    if dated.empty:
        st.info("Transaction dates are needed for time-based behaviour analysis.")
        return
    dated["Weekday"] = dated["Transaction Date"].dt.day_name()
    dated["Hour"] = dated["Transaction Date"].dt.hour
    a, b, c = st.columns(3)
    a.metric("Average transaction", f"₹{dated['Amount'].mean():,.2f}")
    b.metric("Most-used payment mode", str(dated["Payment Mode"].mode().iloc[0]))
    c.metric("Most active weekday", str(dated["Weekday"].mode().iloc[0]))
    weekday_order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    weekday = dated.groupby("Weekday", as_index=False)["Amount"].sum()
    weekday["Weekday"] = pd.Categorical(weekday["Weekday"], categories=weekday_order, ordered=True)
    weekday = weekday.sort_values("Weekday")
    fig = px.bar(weekday, x="Weekday", y="Amount", title="Spending by weekday")
    fig.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", font_color="white")
    st.plotly_chart(fig, use_container_width=True)
    fig = px.histogram(dated, x="Hour", y="Amount", histfunc="sum", nbins=24, title="Spending by hour of day")
    fig.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", font_color="white")
    st.plotly_chart(fig, use_container_width=True)
    st.caption("Time-of-day analysis uses the hour stored in the transaction date/time. If your database stores dates only, hour-level insights will be limited.")


def _ensure_budget_table():
    conn = get_connection()
    try:
        conn.execute("""CREATE TABLE IF NOT EXISTS budgets (
            user_id INTEGER NOT NULL,
            month TEXT NOT NULL,
            monthly_limit REAL NOT NULL,
            updated_at TEXT DEFAULT CURRENT_TIMESTAMP,
            PRIMARY KEY (user_id, month),
            FOREIGN KEY (user_id) REFERENCES users(user_id)
        )""")
        conn.commit()
    finally:
        conn.close()


def show_budget_savings(user_id):
    st.title("Budget & Savings")
    st.caption("Set a monthly spending limit and monitor your progress.")
    _ensure_budget_table()
    month = date.today().strftime("%Y-%m")
    conn = get_connection()
    try:
        row = conn.execute("SELECT monthly_limit FROM budgets WHERE user_id=? AND month=?", (user_id, month)).fetchone()
    finally:
        conn.close()
    current_limit = float(row[0]) if row else 0.0
    with st.form("paytrack_budget_form"):
        limit = st.number_input("Monthly budget (₹)", min_value=0.0, value=current_limit, step=500.0)
        save = st.form_submit_button("Save monthly budget", use_container_width=True)
    if save:
        if limit <= 0:
            st.error("Enter a budget greater than zero.")
        else:
            conn = get_connection()
            try:
                conn.execute("""INSERT INTO budgets(user_id, month, monthly_limit) VALUES(?,?,?)
                    ON CONFLICT(user_id, month) DO UPDATE SET monthly_limit=excluded.monthly_limit, updated_at=CURRENT_TIMESTAMP""",
                    (user_id, month, float(limit)))
                conn.commit()
            finally:
                conn.close()
            st.success("Monthly budget saved.")
            st.rerun()
    df = _transactions(user_id)
    if df.empty:
        st.info("Your budget is saved. Add transactions to see usage.")
        return
    dated = df.dropna(subset=["Transaction Date"])
    spent = float(dated.loc[dated["Transaction Date"].dt.strftime("%Y-%m") == month, "Amount"].sum())
    if current_limit <= 0 and not (save and limit > 0):
        st.info("Set your monthly budget above to see the savings tracker.")
        return
    active_limit = float(limit) if save and limit > 0 else current_limit
    if active_limit > 0:
        remaining = active_limit - spent
        st.metric("Spent this month", f"₹{spent:,.2f}", delta=f"₹{remaining:,.2f} remaining" if remaining >= 0 else f"₹{abs(remaining):,.2f} over budget", delta_color="normal" if remaining >= 0 else "inverse")
        st.progress(min(spent / active_limit, 1.0))
        st.caption(f"{spent/active_limit:.1%} of your monthly budget used.")


def show_ai_financial_assistant(user_id):
    st.title("AI Financial Assistant")
    st.caption("Ask questions about the transactions saved in your PayTrack account.")
    df = _transactions(user_id)
    if _empty_message(df):
        return
    prompt = st.text_input("Ask a question", placeholder="Example: Which category did I spend the most on?")
    if st.button("Analyse", key="financial_assistant_analyse"):
        q = prompt.lower().strip()
        if not q:
            st.warning("Type a question first.")
        elif any(word in q for word in ["highest", "most", "top", "category"]):
            totals = df.groupby("Category")["Amount"].sum().sort_values(ascending=False)
            st.info(f"Your highest spending category is {totals.index[0]} with ₹{totals.iloc[0]:,.2f}.")
        elif any(word in q for word in ["payment", "mode", "upi", "cash", "card"]):
            totals = df.groupby("Payment Mode")["Amount"].sum().sort_values(ascending=False)
            st.info(f"Your highest-spend payment method is {totals.index[0]} with ₹{totals.iloc[0]:,.2f}.")
        elif any(word in q for word in ["average", "avg"]):
            st.info(f"Your average transaction amount is ₹{df['Amount'].mean():,.2f}.")
        elif any(word in q for word in ["total", "spent", "spending"]):
            st.info(f"Your recorded total spending is ₹{df['Amount'].sum():,.2f} across {len(df)} transactions.")
        else:
            st.info("I can currently answer questions about total spending, average transaction, top category and payment method using your saved data.")
    st.caption("This is an in-app data assistant using rule-based analysis; it is not connected to an external generative AI service.")


def show_reports_export(user_id):
    st.title("Reports & Export")
    st.caption("Download a copy of your transaction history for your records.")
    df = _transactions(user_id)
    if _empty_message(df):
        return
    st.metric("Transactions in report", len(df))
    st.metric("Total recorded spending", f"₹{df['Amount'].sum():,.2f}")
    export = df.drop(columns=["User ID"]).copy()
    export["Transaction Date"] = export["Transaction Date"].dt.strftime("%Y-%m-%d")
    csv = export.to_csv(index=False).encode("utf-8-sig")
    st.download_button("Download transactions (CSV)", data=csv, file_name=f"paytrack_transactions_{date.today().isoformat()}.csv", mime="text/csv", use_container_width=True)
    st.dataframe(export, use_container_width=True, hide_index=True)


def show_settings_profile(user_id):
    st.title("Settings & Profile")
    st.caption("View your account information and application preferences.")
    conn = get_connection()
    try:
        user = conn.execute("SELECT username, email, created_at FROM users WHERE user_id=?", (user_id,)).fetchone()
    finally:
        conn.close()
    if not user:
        st.error("Account details could not be found.")
        return
    st.markdown("### Account profile")
    st.text_input("Account created", value=str(user[2] or "Not available"), disabled=True)
    with st.form("paytrack_profile_form"):
        new_username = st.text_input("Username", value=user[0] or "")
        new_email = st.text_input("Email address", value=user[1] or "")
        save_profile = st.form_submit_button("Save profile changes", use_container_width=True)
    if save_profile:
        if not new_username.strip() or not new_email.strip() or "@" not in new_email:
            st.error("Enter a valid username and email address.")
        else:
            try:
                conn = get_connection()
                try:
                    conn.execute("UPDATE users SET username=?, email=? WHERE user_id=?",
                                 (new_username.strip(), new_email.strip(), user_id))
                    conn.commit()
                finally:
                    conn.close()
                st.session_state.username = new_username.strip()
                st.success("Profile updated successfully.")
                st.rerun()
            except sqlite3.IntegrityError:
                st.error("That username or email address is already in use.")
            except Exception as exc:
                st.error(f"Profile could not be updated: {exc}")
    st.markdown("### Preferences")
    st.info("PayTrack currently uses Indian Rupees (₹). Your account and transaction data are stored in the local SQLite database.")

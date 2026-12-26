
import pandas as pd
from sklearn.linear_model import LinearRegression


class SpendingPrediction:

    def __init__(self):

        self.model = LinearRegression()

    def train(self, data):

        self.model.fit(
            data[["month"]],
            data["amount"]
        )

        return self.model

    def predict(self, next_month):

        prediction = self.model.predict(
            pd.DataFrame({"month": [next_month]})
        )

        return max(0, float(prediction[0]))


def predict_spending(data):

    data = data.copy()

    if "Amount" in data.columns:
        data["amount"] = pd.to_numeric(
            data["Amount"], errors="coerce"
        )

    if "Transaction Date" in data.columns:
        data["transaction_date"] = pd.to_datetime(
            data["Transaction Date"], errors="coerce"
        )

    if "transaction_date" not in data.columns:
        raise ValueError("Transaction date column not found.")

    data["amount"] = pd.to_numeric(
        data["amount"], errors="coerce"
    )

    data = data.dropna(
        subset=["amount", "transaction_date"]
    )

    if data.empty:
        return None

    data["month_period"] = (
        data["transaction_date"].dt.to_period("M")
    )

    monthly_data = (
        data.groupby("month_period")["amount"]
        .sum()
        .reset_index()
    )

    if len(monthly_data) < 2:
        return None

    monthly_data["month"] = range(len(monthly_data))

    prediction_model = SpendingPrediction()

    prediction_model.train(monthly_data)

    next_month = len(monthly_data)

    return prediction_model.predict(next_month)


if __name__ == "__main__":

    print("PAYTRACK SPENDING PREDICTION MODEL")
    print("Spending prediction model initialized successfully!")

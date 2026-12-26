
import pandas as pd
from sklearn.ensemble import IsolationForest


class AnomalyDetection:

    def __init__(self, contamination=0.05):

        self.model = IsolationForest(
            contamination=contamination,
            random_state=42
        )

    def detect(self, data):

        result = data.copy()

        features = result[["amount"]].copy()

        predictions = self.model.fit_predict(features)

        result["anomaly_status"] = [
            "Unusual" if value == -1 else "Normal"
            for value in predictions
        ]

        return result


def detect_anomalies(data):

    data = data.copy()

    if "Amount" in data.columns:
        data["amount"] = pd.to_numeric(
            data["Amount"], errors="coerce"
        )

    if "amount" not in data.columns:
        raise ValueError("Amount column not found.")

    data["amount"] = pd.to_numeric(
        data["amount"], errors="coerce"
    )

    data = data.dropna(subset=["amount"])

    if len(data) < 10:
        return None

    if data["amount"].nunique() < 2:
        return None

    detector = AnomalyDetection()

    return detector.detect(data)


if __name__ == "__main__":

    print("PAYTRACK ANOMALY DETECTION MODEL")
    print("Anomaly detection model initialized successfully!")

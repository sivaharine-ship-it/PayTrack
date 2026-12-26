
import pandas as pd

from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler


class SpendingClustering:

    def __init__(self, n_clusters=3):

        self.scaler = StandardScaler()

        self.model = KMeans(
            n_clusters=n_clusters,
            random_state=42,
            n_init=10
        )

    def train(self, data):

        features = data[["amount"]].copy()

        scaled_data = self.scaler.fit_transform(features)

        result = data.copy()

        result["spending_cluster"] = self.model.fit_predict(
            scaled_data
        )

        return result


def perform_clustering(data):

    data = data.copy()

    # Support both database column formats
    if "Amount" in data.columns:
        data["amount"] = pd.to_numeric(
            data["Amount"], errors="coerce"
        )

    if "amount" not in data.columns:
        raise ValueError("Amount column not found.")

    data = data.dropna(subset=["amount"])

    if len(data) < 3:
        return None

    if data["amount"].nunique() < 3:
        return None

    clustering = SpendingClustering(n_clusters=3)

    result = clustering.train(data)

    return result


if __name__ == "__main__":

    print("PAYTRACK CLUSTERING MODEL")
    print("Clustering model initialized successfully!")

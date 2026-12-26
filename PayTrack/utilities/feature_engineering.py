
import pandas as pd


def create_features(data):

    data = data.copy()

    # Convert date column
    data["date"] = pd.to_datetime(data["date"])

    # Extract date-based features
    data["day"] = data["date"].dt.day
    data["month"] = data["date"].dt.month
    data["day_of_week"] = data["date"].dt.dayofweek

    # Calculate transaction amount features
    data["amount_log"] = (
        data["amount"].clip(lower=0).apply(lambda x: __import__("math").log1p(x))
    )

    return data


if __name__ == "__main__":
    print("PAYTRACK FEATURE ENGINEERING")
    print("Feature engineering module ready!")

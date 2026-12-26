import pandas as pd
import os


def load_transaction_data(file_path):

    if not os.path.exists(file_path):
        raise FileNotFoundError(
            f"Dataset not found: {file_path}"
        )

    data = pd.read_csv(file_path)

    return data


def clean_transaction_data(data):

    # Remove duplicate records
    data = data.drop_duplicates()

    # Remove rows with missing essential values
    data = data.dropna(
        subset=["transaction_id", "amount", "category"]
    )

    # Convert amount into numeric format
    data["amount"] = pd.to_numeric(
        data["amount"], errors="coerce"
    )

    data = data.dropna(subset=["amount"])

    return data


if __name__ == "__main__":

    print("PAYTRACK DATA PREPROCESSING")

    print("Data preprocessing module ready!")
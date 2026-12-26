
from database.db_connection import get_connection


def add_transaction(user_id, amount, category, payment_mode, transaction_date):

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO transactions
        (user_id, amount, category, payment_mode, transaction_date)
        VALUES (?, ?, ?, ?, ?)
    """, (
        user_id,
        amount,
        category,
        payment_mode,
        transaction_date
    ))

    connection.commit()
    connection.close()

    return True


def get_transactions(user_id):

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM transactions
        WHERE user_id = ?
        ORDER BY transaction_date DESC
    """, (user_id,))

    transactions = cursor.fetchall()

    connection.close()

    return transactions


def delete_transaction(transaction_id, user_id):

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        DELETE FROM transactions
        WHERE transaction_id = ? AND user_id = ?
    """, (transaction_id, user_id))

    connection.commit()

    deleted = cursor.rowcount > 0

    connection.close()

    return deleted


if __name__ == "__main__":

    print("PAYTRACK DATABASE OPERATIONS")
    print("Database operations module ready!")

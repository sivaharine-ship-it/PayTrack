
import bcrypt
from database.db_connection import get_connection


def login_user(username, password):

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT user_id, username, password_hash
            FROM users
            WHERE username = ?
        """, (username,))

        user = cursor.fetchone()

        if user is None:
            return False, "User not found."

        stored_password = user[2].encode("utf-8")

        if bcrypt.checkpw(
            password.encode("utf-8"),
            stored_password
        ):
            return True, {
                "user_id": user[0],
                "username": user[1]
            }

        return False, "Incorrect password."

    finally:
        connection.close()


if __name__ == "__main__":
    print("PAYTRACK LOGIN MODULE")
    print("Login module ready!")

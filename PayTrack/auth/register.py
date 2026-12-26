
import bcrypt
from database.db_connection import get_connection


def register_user(username, email, password):

    connection = get_connection()

    try:
        password_hash = bcrypt.hashpw(
            password.encode("utf-8"),
            bcrypt.gensalt()
        )

        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO users (username, email, password_hash)
            VALUES (?, ?, ?)
        """, (
            username,
            email,
            password_hash.decode("utf-8")
        ))

        connection.commit()

        return True, "Registration successful!"

    except Exception:
        return False, "Username or email already exists."

    finally:
        connection.close()


if __name__ == "__main__":
    print("PAYTRACK USER REGISTRATION MODULE")
    print("Registration module ready!")

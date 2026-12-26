
from auth.register import register_user
from auth.login import login_user


def create_account(username, email, password):
    return register_user(username, email, password)


def authenticate_user(username, password):
    return login_user(username, password)


if __name__ == "__main__":
    print("PAYTRACK AUTHENTICATION CONTROLLER")
    print("Authentication controller ready!")

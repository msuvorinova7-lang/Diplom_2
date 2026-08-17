import uuid


def generate_user():
    unique_id = uuid.uuid4().hex

    return {
        "email": f"test_{unique_id}@example.com",
        "password": "Password123",
        "name": f"TestUser{unique_id}"
    }

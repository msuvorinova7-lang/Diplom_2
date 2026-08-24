import requests

from src.data.api_information import BASE_URL


class UserAPI:

    def create_user(self, payload):
        return requests.post(
            f"{BASE_URL}/api/auth/register",
            json=payload
        )

    def login_user(self, payload):
        return requests.post(
            f"{BASE_URL}/api/auth/login",
            json=payload
        )

    def delete_user(self, token):
        return requests.delete(
            f"{BASE_URL}/api/auth/user",
            headers={"Authorization": token}
        )

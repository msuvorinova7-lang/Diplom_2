import requests


class UserAPI:
    BASE_URL = "https://stellarburgers.education-services.ru"

    def create_user(self, payload):
        return requests.post(
            f"{self.BASE_URL}/api/auth/register",
            json=payload
        )

    def login_user(self, payload):
        return requests.post(
            f"{self.BASE_URL}/api/auth/login",
            json=payload
        )

    def delete_user(self, token):
        return requests.delete(
            f"{self.BASE_URL}/api/auth/user",
            headers={"Authorization": token}
        )

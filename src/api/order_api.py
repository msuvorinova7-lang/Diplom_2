import requests


class OrderAPI:
    BASE_URL = "https://stellarburgers.education-services.ru"

    def create_order(self, ingredients=None, token=None):
        headers = {}

        if token:
            headers["Authorization"] = token

        payload = {}

        if ingredients is not None:
            payload["ingredients"] = ingredients

        return requests.post(
            f"{self.BASE_URL}/api/orders",
            json=payload,
            headers=headers
        )

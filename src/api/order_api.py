import requests

from src.data.api_information import BASE_URL


class OrderAPI:

    def create_order(self, ingredients=None, token=None):
        headers = {}

        if token:
            headers["Authorization"] = token

        payload = {}

        if ingredients is not None:
            payload["ingredients"] = ingredients

        return requests.post(
            f"{BASE_URL}/api/orders",
            json=payload,
            headers=headers
        )

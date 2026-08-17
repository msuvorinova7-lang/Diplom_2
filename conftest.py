import pytest

from src.api.user_api import UserAPI
from src.api.order_api import OrderAPI
from src.helpers.user_helpers import generate_user


@pytest.fixture
def user_api():
    return UserAPI()


@pytest.fixture
def order_api():
    return OrderAPI()


@pytest.fixture
def test_user(user_api):
    user_data = generate_user()

    response = user_api.create_user(user_data)

    assert response.status_code == 200

    token = response.json()["accessToken"]

    yield user_data, token

    user_api.delete_user(token)

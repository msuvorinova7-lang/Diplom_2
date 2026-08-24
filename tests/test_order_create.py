import allure

from src.data.api_information import ORDER_MISSING_INGREDIENTS
from src.data.test_data import VALID_INGREDIENTS, INVALID_INGREDIENT


class TestOrderCreate:

    @allure.title("Создание заказа авторизованным пользователем с ингредиентами")
    @allure.description(
        "Проверка создания заказа авторизованным пользователем "
        "с валидными ингредиентами"
    )
    def test_create_order_authorized_with_ingredients(
        self, order_api, test_user
    ):
        _, token = test_user

        with allure.step("Создать заказ с валидными ингредиентами"):
            response = order_api.create_order(
                ingredients=VALID_INGREDIENTS,
                token=token
            )

        assert response.status_code == 200
        assert response.json()["success"] is True
        assert "order" in response.json()

    @allure.title("Создание заказа без авторизации с ингредиентами")
    @allure.description(
        "Проверка создания заказа неавторизованным пользователем "
        "с валидными ингредиентами"
    )
    def test_create_order_unauthorized_with_ingredients(self, order_api):
        with allure.step("Создать заказ без авторизации"):
            response = order_api.create_order(
                ingredients=VALID_INGREDIENTS
            )

        assert response.status_code == 200
        assert response.json()["success"] is True
        assert "order" in response.json()

    @allure.title("Создание заказа авторизованным пользователем без ингредиентов")
    @allure.description(
        "Проверка невозможности создания заказа без ингредиентов "
        "для авторизованного пользователя"
    )
    def test_create_order_authorized_without_ingredients(
        self, order_api, test_user
    ):
        _, token = test_user

        with allure.step("Создать заказ без ингредиентов"):
            response = order_api.create_order(token=token)

        assert response.status_code == 400
        assert response.json()["success"] is False
        assert response.json()["message"] == ORDER_MISSING_INGREDIENTS

    @allure.title("Создание заказа без авторизации и без ингредиентов")
    @allure.description(
        "Проверка невозможности создания заказа без ингредиентов "
        "для неавторизованного пользователя"
    )
    def test_create_order_unauthorized_without_ingredients(self, order_api):
        with allure.step("Создать заказ без авторизации и ингредиентов"):
            response = order_api.create_order()

        assert response.status_code == 400
        assert response.json()["success"] is False
        assert response.json()["message"] == ORDER_MISSING_INGREDIENTS

    @allure.title("Создание заказа с неверным хешем ингредиента")
    @allure.description(
        "Проверка ошибки при создании заказа с несуществующим "
        "хешем ингредиента"
    )
    def test_create_order_with_invalid_ingredient(self, order_api):
        with allure.step("Создать заказ с невалидным хешем ингредиента"):
            response = order_api.create_order(
                ingredients=[INVALID_INGREDIENT]
            )

        assert response.status_code == 500
        assert "Internal Server Error" in response.text

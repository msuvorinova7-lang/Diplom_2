import allure

from src.helpers.user_helpers import generate_user
from src.data.test_data import INVALID_LOGIN_DATA


class TestUserLogin:

    @allure.title("Вход под существующим пользователем")
    @allure.description("Проверка успешного входа зарегистрированного пользователя")
    def test_login_existing_user(self, user_api):
        user_data = generate_user()

        with allure.step("Создать пользователя"):
            create_response = user_api.create_user(user_data)

        assert create_response.status_code == 200

        token = create_response.json()["accessToken"]

        try:
            with allure.step("Выполнить вход под существующим пользователем"):
                login_response = user_api.login_user({
                "email": user_data["email"],
                "password": user_data["password"]
            })

            assert login_response.status_code == 200
            assert login_response.json()["success"] is True
            assert "accessToken" in login_response.json()
            assert "refreshToken" in login_response.json()

        finally:
            user_api.delete_user(token)

    @allure.title("Вход с неверным логином и паролем")
    @allure.description("Проверка невозможности входа с некорректными данными")
    def test_login_with_invalid_credentials(self, user_api):
        with allure.step("Выполнить вход с неверными данными"):
            response = user_api.login_user(INVALID_LOGIN_DATA)

        assert response.status_code == 401
        assert response.json()["success"] is False

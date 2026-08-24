import allure

from src.helpers.user_helpers import generate_user
from src.data.test_data import USER_WITHOUT_EMAIL


class TestUserCreate:

    @allure.title("Создание уникального пользователя")
    @allure.description("Проверка успешной регистрации нового уникального пользователя")
    def test_create_unique_user(self, user_api):
        user_data = generate_user()

        with allure.step("Отправить запрос на создание уникального пользователя"):
            response = user_api.create_user(user_data)

        assert response.status_code == 200
        assert response.json()["success"] is True
        assert "accessToken" in response.json()
        assert "refreshToken" in response.json()

        user_api.delete_user(response.json()["accessToken"])

    @allure.title("Создание уже зарегистрированного пользователя")
    @allure.description("Проверка невозможности повторной регистрации существующего пользователя")
    def test_create_existing_user(self, user_api):
        user_data = generate_user()

        with allure.step("Создать пользователя"):
            create_response = user_api.create_user(user_data)

        assert create_response.status_code == 200

        token = create_response.json()["accessToken"]

        try:
            with allure.step("Повторно отправить запрос на регистрацию"):
                duplicate_response = user_api.create_user(user_data)

            assert duplicate_response.status_code == 403
            assert duplicate_response.json()["success"] is False

        finally:
            user_api.delete_user(token)

    @allure.title("Создание пользователя без обязательного поля")
    @allure.description("Проверка регистрации пользователя без email")
    def test_create_user_without_required_field(self, user_api):
        with allure.step("Отправить запрос без обязательного поля email"):
            response = user_api.create_user(USER_WITHOUT_EMAIL)

        assert response.status_code == 403
        assert response.json()["success"] is False

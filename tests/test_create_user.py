import allure
import requests
import pytest
from data import BASE_URL, USER, NAME, EMAIL, PASSWORD, USER_ALREADY_EXISTS_ERROR_MESSAGE

class TestCreateUser:

#Создать уникального пользователя
    @allure.title('Создать уникального пользователя')
    def test_create_user(self, get_payload):
        response = requests.post(f'{BASE_URL}{USER}', data = get_payload)
        assert response.status_code == 200


#Создать пользователя, который уже зарегистрирован
    @allure.title('Создать пользователя, который уже зарегистрирован')
    def test_create_user_already_exists(self, get_payload):
        response_user = requests.post(f'{BASE_URL}{USER}', data = get_payload)
        payload = {"email": EMAIL, "password": PASSWORD, "name": NAME, }
        response = requests.post(f'{BASE_URL}{USER}', data = payload)
        assert response.status_code == 403 and response.json()['message'] == USER_ALREADY_EXISTS_ERROR_MESSAGE


#Создать пользователя и не заполнить одно из обязательных полей
    @allure.title('Создать пользователя и не заполнить одно из обязательных полей')
    @pytest.mark.parametrize('name, email, password', [['', PASSWORD, NAME], [EMAIL, '', NAME], [EMAIL, PASSWORD, '']])
    def test_create_user_without_required_field(self, name, email, password):
        payload = {"email": email, "password": password, "name": name, }
        response = requests.post(f'{BASE_URL}{USER}', data = payload)
        assert response.status_code == 403
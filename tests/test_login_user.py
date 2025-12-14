import allure
import requests
from data import LOGIN_USER_ERROR_MESSAGE, BASE_URL, PASSWORD, NAME, LOGIN_USER


class TestLoginUser:

#Логин под существующим пользователем
    @allure.title('Логин под существующим пользователем')
    def test_login_user_valid_name_password(self, create_user):
        payload = {"email": create_user.json()['user']['email'], "password": PASSWORD, "name": create_user.json()['user']['name']}
        response = requests.post(f'{BASE_URL}{LOGIN_USER}', data = payload)
        assert response.status_code == 200 


#Логин с неверным логином и паролем
    @allure.title('Логин с неверным логином и паролем')
    def test_login_user_invalid_name_password(self, create_user):
        payload = {"email": create_user.json()['user']['email'], "password": "qwerty123", "name": NAME}
        response = requests.post(f'{BASE_URL}{LOGIN_USER}', data = payload)
        assert response.status_code == 401 and response.json()['message'] == LOGIN_USER_ERROR_MESSAGE
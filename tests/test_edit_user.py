import allure
import requests
from data import BASE_URL, USER, UNAUTHORIZED_ERROR_MESSAGE


class TestEditUser:

#Изменение данных пользователя с авторизацией
    @allure.title('Изменение данных пользователя с авторизацией')
    def test_edit_user_with_authorized(self, create_user, get_payload):
        response = requests.patch(f'{BASE_URL}{USER}', data = get_payload, headers={'authorization': create_user.json()['accessToken']})
        assert response.status_code == 200


#Изменение данных пользователя без авторизации
    @allure.title('Изменение данных пользователя без авторизации')
    def test_edit_user_unauthorized(self, create_user, get_payload):
        response = requests.patch(f'{BASE_URL}{USER}', data = get_payload)
        assert response.status_code == 401 and response.json()['message'] == UNAUTHORIZED_ERROR_MESSAGE
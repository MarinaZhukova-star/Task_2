import allure
import requests
from data import BASE_URL, ORDER, NOT_AUTHORISED_ERROR_MESSAGE


class TestGetUserOrder:

#Получение заказов авторизованного пользователя    
    @allure.title('Получение заказов авторизованного пользователя')
    def test_get_order_authorization_user(self, login_user, get_list_ingredients):
        payload = {"ingredients": get_list_ingredients}
        requests.post(f'{BASE_URL}{ORDER}', data = payload, headers = {'authorization': login_user.json()['accessToken']})
        response = requests.get(f'{BASE_URL}{ORDER}', headers = {'authorization': login_user.json()['accessToken']})
        assert response.status_code == 200


#Получение заказов неавторизованного пользователя
    @allure.title('Получение заказов неавторизованного пользователя')
    def test_get_order_not_authorization_user(self, get_list_ingredients):
        payload = {"ingredients": get_list_ingredients}
        requests.post(f'{BASE_URL}{ORDER}', data = payload)
        response = requests.get(f'{BASE_URL}{ORDER}')
        assert response.status_code == 401 and response.json()['message'] == NOT_AUTHORISED_ERROR_MESSAGE
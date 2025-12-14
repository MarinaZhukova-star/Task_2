import allure
import requests
from data import BASE_URL, ORDER, ORDER_WITHOUT_INGREDIENT_ERROR_MESSAGE

class TestCreateOrder:

#Создание заказа с авторизацией
    @allure.title('Создание заказа с авторизацией')
    def test_create_order_with_authorized(self, login_user, get_list_ingredients):
        payload = {"ingredients": get_list_ingredients}
        response = requests.post(f'{BASE_URL}{ORDER}', data = payload, headers = {'Authorization': login_user.json()['accessToken']})
        assert response.status_code == 200
        

#Создание заказа без авторизации
    @allure.title('Создание заказа без авторизации')
    def test_create_order_unauthorized(self, get_list_ingredients):
        payload = {"ingredients": get_list_ingredients}
        response = requests.post(f'{BASE_URL}{ORDER}', data = payload)
        assert response.status_code == 200

#Создание заказа с ингридиентами
    @allure.title('Создание заказа с ингридиентами')
    def test_create_order_with_ingredient(self, get_list_ingredients):
        payload = {"ingredients": get_list_ingredients}
        response = requests.post(f'{BASE_URL}{ORDER}', data = payload)
        assert response.status_code == 200


#Создание заказа без ингридиентов
    @allure.title('Создание заказа без ингридиентов')
    def test_create_order_without_ingredient(self):
        payload = {"ingredients": ''}
        response = requests.post(f'{BASE_URL}{ORDER}', data = payload)
        assert response.status_code == 400 and response.json()['message'] == ORDER_WITHOUT_INGREDIENT_ERROR_MESSAGE


#Создание заказа с неверным хешем ингридиентов
    @allure.title('Создание заказа с неверным хешем ингридиентов')
    def test_create_order_with_invalid_hash_ingredients(self, get_list_ingredients):
        payload = {"ingredients": ['13a8a1a91a1a11221aaaaa99']}
        response = requests.post(f'{BASE_URL}{ORDER}', data = payload)
        assert response.status_code == 500
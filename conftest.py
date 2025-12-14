import pytest
import requests

from data import BASE_URL, USER, LOGIN_USER, GET_LIST_INGREDIENTS, ORDER, NAME, EMAIL, PASSWORD

@pytest.fixture()
def get_payload():
    payload = {"email": EMAIL, "password": PASSWORD, "name": NAME, }
    yield payload

#Создание пользователя
@pytest.fixture()
def create_user():
    payload = {"email": EMAIL, "password": PASSWORD, "name": NAME}
    response = requests.post(f'{BASE_URL}{USER}', data = payload)
    yield response

#Удаление пользователя
@pytest.fixture()
def delete_user(access_token):
    headers = {'Authorization': access_token}
    requests.delete(f'{BASE_URL}{USER}', headers = headers)

#Логин пользователя
@pytest.fixture()
def login_user(create_user):
    payload = {"email": create_user.json()['user']['email'], "password": PASSWORD, "name": create_user.json()['user']['name']}
    response = requests.post(f'{BASE_URL}{LOGIN_USER}', data = payload)
    yield response

#Получение списка ингридиентов
@pytest.fixture()
def get_list_ingredients():
    ingredients = []
    response = requests.get(f'{BASE_URL}{GET_LIST_INGREDIENTS}')
    for i in response.json()['data']:
        ingredients.append(i.get('_id'))
    yield ingredients

#Создание заказ
@pytest.fixture()
def create_order(get_list_ingredients):
    payload = {"ingredients": get_list_ingredients}
    response = requests.post(f'{BASE_URL}{ORDER}', data=payload)
    yield response





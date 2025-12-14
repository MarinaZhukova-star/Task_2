from faker import Faker

faker = Faker('ru_RU')
def create_name():
    return faker.first_name()

def create_password():
    return faker.password(length=5, special_chars=True, upper_case=True, lower_case=True)

def create_email():
    return faker.email()

EMAIL = create_email()
PASSWORD = create_password()
NAME = create_name()


BASE_URL = 'https://stellarburgers.education-services.ru/api'
CREATE_USER = '/auth/register'
USER = '/auth/user'
LOGIN_USER = '/auth/login'
ORDER = '/orders'
GET_LIST_INGREDIENTS = '/ingredients'

LOGIN_USER_ERROR_MESSAGE = 'email or password are incorrect'
USER_ALREADY_EXISTS_ERROR_MESSAGE = 'User already exists'
NOT_AUTHORISED_ERROR_MESSAGE = 'You should be authorised'
UNAUTHORIZED_ERROR_MESSAGE = 'You should be authorised'
ORDER_WITHOUT_INGREDIENT_ERROR_MESSAGE = 'Ingredient ids must be provided'





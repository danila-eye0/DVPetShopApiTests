import pytest
import requests

BASE_URL = 'https://petstore.swagger.rv-school.ru/api/v3'


@pytest.fixture(scope='function')
def create_pet():
    """Создание питомца"""
    payload = {
        "id": 1,
        "name": "Buddy",
        "status": "available",
        "tags": [{"id": 1, "name": "rv-fixture"}] #удалить
    }
    response = requests.post(url=f'{BASE_URL}/pet', json=payload)
    assert response.status_code == 200
    print('фикстура create_pet')
    return response.json()

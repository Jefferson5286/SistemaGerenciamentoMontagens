from pytest import mark
from rest_framework.test import APIClient


client = APIClient()


@mark.django_db
def test_user_register(cli: APIClient):
    response = cli.post('/api/register/', format='json', data={
      "password": "123123",
      "name": "jefferson",
      "email": "jefferson@email.com",
      "phone": "31173823805"
    })

    assert response.status_code == 201


@mark.django_db
def test_user_login(cli: APIClient):
    response = cli.post('/api/register/', format='json', data={
        "password": "123123",
        "name": "jefferson",
        "email": "jefferson@email.com",
        "phone": "31173823805"
    })

    pr = response.json()['pr']

    response = cli.post('/api/login/', format='json', data={
        'password': '123123',
        'pr': pr
    })

    assert response.status_code == 200

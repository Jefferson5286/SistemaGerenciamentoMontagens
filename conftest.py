from pytest import fixture
from rest_framework.test import APIClient
from api.models import UserModel
from toolbox.types import Collection, UserCollection


@fixture
def client():
    return APIClient()


@fixture
def user():
    client = APIClient()

    admin_body = {
      "password": "123123",
      "name": "jefferson",
      "email": "jefferson@email.com",
      "phone": "31173823805"
    }
    assembler_body = {
        "password": "123123",
        "name": "ADM do carai",
        "email": "admin.jefferson@email.com",
        "phone": "31173823805"
    }

    register_admin_response = client.post('/api/register/', admin_body, format='json')
    register_assembler_response = client.post('/api/register/', assembler_body, format='json')

    login_admin = client.post('/api/login/', {
        'pr': register_admin_response.json()['pr'],
        'password': admin_body['password'],
    }, format='json')

    login_assembler = client.post('/api/login/', {
        'pr': register_assembler_response.json()['pr'],
        'password': assembler_body['password'],
    }, format='json')

    user = UserModel.objects.get(id=register_admin_response.json()['id'])
    user.is_approved = True
    user.is_admin = True
    user.save()

    user = UserModel.objects.get(id=register_assembler_response.json()['id'])
    user.is_approved = True
    user.save()

    collection = Collection(
        admin=UserCollection(login_admin.json(), register_admin_response.json()),
        assembler=UserCollection(login_assembler.json(), register_assembler_response.json()),
    )

    assert UserModel.objects.get(id=register_admin_response.json()['id']).is_approved
    assert UserModel.objects.get(id=register_admin_response.json()['id']).is_admin
    assert UserModel.objects.get(id=register_assembler_response.json()['id']).is_approved

    return collection

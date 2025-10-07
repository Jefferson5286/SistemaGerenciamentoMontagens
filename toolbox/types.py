from django.http import HttpRequest
from rest_framework.request import Request as DRFRequest

from api.models import UserModel


class Request(DRFRequest, HttpRequest):
    user: UserModel


class UserCollection:
    token: dict
    data: dict

    def __init__(self, token: dict, data: dict):
        self.token = token
        self.data = data


class Collection:
    admin: UserCollection
    assembler: UserCollection

    def __init__(self, admin: UserCollection, assembler: UserCollection):
        self.admin = admin
        self.assembler = assembler

from django.conf import settings
from jwt import decode, encode, InvalidTokenError
from rest_framework.authentication import BaseAuthentication

from datetime import datetime, timedelta, timezone

from api.models import UserModel, TokenBlackListModel
from toolbox.exceptions import UnauthorizedError
from toolbox.types import Request


def decode_token(token):
    return decode(token, settings.SECRET_KEY, algorithms=['HS256'])


def encode_token(id: int, registre: str, days: int):
    return encode(
        payload={
            'id': id,
            'exp': datetime.now(timezone.utc)+ timedelta(days=days),
            'reg': registre
        },
        key=settings.SECRET_KEY,
        algorithm='HS256'
    )


class BearerAuthorization(BaseAuthentication):
    def authenticate(self, request: Request):
        try:
            auth = request.headers.get('Authorization')
            parts = auth.split(' ')

            if parts[0].lower() != 'bearer' or len(parts) != 2:
                print('parts error e bearer')
                raise UnauthorizedError

            data = decode_token(parts[1])
            user = UserModel.objects.get(id=data['id'])


            if TokenBlackListModel.objects.filter(registre=data['reg']).exists():
                raise UnauthorizedError

            return user, data

        except (InvalidTokenError, UserModel.DoesNotExist, KeyError, IndexError, AttributeError):
            raise UnauthorizedError

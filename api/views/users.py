from uuid import uuid4

from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes, authentication_classes
from rest_framework.generics import CreateAPIView, RetrieveAPIView, ListAPIView, get_object_or_404
from rest_framework.exceptions import NotFound, ValidationError
from django.contrib.auth.hashers import check_password

from api.models import UserModel, TokenBlackListModel
from api.serializers.user import AuthSerializer, UserSerializer
from toolbox.pagination import BasePagination
from toolbox.permissions import AdminPermission
from toolbox.auth import encode_token, BearerAuthorization
from toolbox.exceptions import UnauthorizedError, BadRequestError
from toolbox.types import Request


class CreateUserView(CreateAPIView):
    serializer_class = UserSerializer
    queryset = UserModel.objects.all()


class UserDetailView(RetrieveAPIView):
    serializer_class = UserSerializer
    authentication_classes = (BearerAuthorization,)
    queryset = UserModel.objects.all()

    # noinspection PyTypeChecker
    def get_object(self):
        request: Request = self.request

        user_id = request.query_params.get('user_id')

        if request.user.is_admin and user_id is not None:
            if not user_id.isdigit():
                raise ValidationError({'user_id': 'O parâmetro deve ser numérico.'})

            return get_object_or_404(UserModel, pk=user_id)

        return request.user


class ListUsers(ListAPIView):
    serializer_class = UserSerializer
    queryset = UserModel.objects.all().order_by('name')
    authentication_classes = (BearerAuthorization,)
    permission_classes = (AdminPermission,)
    pagination_class = BasePagination


@api_view(['POST'])
def create_access_token(request: Request):
    data = AuthSerializer(data=request.data)
    data.is_valid(raise_exception=True)

    try:
        user = UserModel.objects.get(pr=data.validated_data['pr'])
    except UserModel.DoesNotExist:
        raise UnauthorizedError()

    if not check_password(data.validated_data['password'], user.password):
        raise UnauthorizedError()

    token = encode_token(user.id, str(uuid4()), 7)

    return Response({'token': token}, 200)


@api_view(['PUT'])
@authentication_classes([BearerAuthorization])
def refresh_access_token(request: Request):
    new_token = encode_token(request.user.id, str(uuid4()), 7)
    TokenBlackListModel.objects.create(registre=request.auth['reg'])

    return Response({'token': new_token}, 200)


@api_view(['PATCH'])
@authentication_classes([BearerAuthorization])
@permission_classes([AdminPermission])
def update_user_status(request, **kwargs):
    try:
        user = UserModel.objects.get(pk=kwargs['pk'])
        user.is_approved = not user.is_approved

        user.save()

        return Response(status=204)

    except KeyError:
        raise BadRequestError()

    except UserModel.DoesNotExist:
        print('error')
        raise NotFound()

from datetime import date, datetime, timedelta

from rest_framework.generics import ListAPIView, RetrieveAPIView

from api.serializers.balance import BalanceSerializer
from api.models import UserModel
from toolbox.auth import BearerAuthorization
from toolbox.pagination import BasePagination
from toolbox.types import Request


class AllBalanceListView(ListAPIView):
    serializer_class = BalanceSerializer
    authentication_classes = [BearerAuthorization]
    pagination_class = BasePagination

    def get_queryset(self):
        pass


class BalanceDetailView(RetrieveAPIView):
    pass


def balance():
    user = UserModel.objects.get(pk=1)

    user.services.filter()

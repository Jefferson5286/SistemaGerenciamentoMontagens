from datetime import date
from urllib.request import Request

from rest_framework.decorators import api_view, authentication_classes
from rest_framework.exceptions import NotFound
from rest_framework.generics import ListAPIView, RetrieveAPIView
from rest_framework.response import Response

from api.models import ServiceModel
from api.serializers.services import ServiceSerializer
from toolbox.auth import BearerAuthorization
from toolbox.pagination import BasePagination


class AssemblerListServiceView(ListAPIView):
    serializer_class = ServiceSerializer
    pagination_class = BasePagination
    authentication_classes = [BearerAuthorization]

    def get_queryset(self):
        return ServiceModel.objects.filter(assembler=self.request.user).order_by('name')


class AssemblerServiceDetailView(RetrieveAPIView):
    serializer_class = ServiceSerializer
    authentication_classes = [BearerAuthorization]

    def get_queryset(self):
        return ServiceModel.objects.filter(assembler=self.request.user).order_by('name')


@api_view(['patch'])
@authentication_classes([BearerAuthorization])
def assembler_service_finished(request: Request, **params):
    try:
        service = ServiceModel.objects.get(id=params['pk'])
        service.status = 'completed'
        service.finished_in = date.today()

        service.save()

        return Response(status=204)

    except ServiceModel.DoesNotExist:
        return NotFound


@api_view(['patch'])
@authentication_classes([BearerAuthorization])
def assembler_service_accept():
    pass

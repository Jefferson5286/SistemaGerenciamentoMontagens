from datetime import date

from rest_framework.decorators import api_view, permission_classes, authentication_classes
from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView, RetrieveAPIView, UpdateAPIView
from rest_framework.response import Response
from rest_framework.exceptions import NotFound

from api.models import ServiceModel, SubContractorModel, UserModel
from api.serializers.services import ServiceSerializer
from toolbox.auth import BearerAuthorization
from toolbox.exceptions import BadRequestError
from toolbox.pagination import BasePagination
from toolbox.permissions import AdminPermission
from toolbox.types import Request


class ServiceListCreate(ListCreateAPIView):
    serializer_class = ServiceSerializer
    permission_classes = [AdminPermission]
    authentication_classes = [BearerAuthorization]
    pagination_class = BasePagination

    def get_queryset(self):
        contractor_id = self.kwargs.get('contractor_id')
        return ServiceModel.objects.filter(contractor=contractor_id).order_by('name')

    def perform_create(self, serializer):
        contractor = SubContractorModel.objects.get(pk=self.kwargs.get('contractor_id'))
        serializer.save(contractor=contractor)


class ServiceUpdateView(UpdateAPIView):
    serializer_class = ServiceSerializer
    permission_classes = [AdminPermission]
    authentication_classes = [BearerAuthorization]
    http_method_names = ['patch']

    def get_queryset(self):
        contractor_id = self.kwargs.get('contractor_id')
        return ServiceModel.objects.filter(contractor=contractor_id)


class ServiceDetailView(RetrieveUpdateDestroyAPIView):
    serializer_class = ServiceSerializer
    permission_classes = [AdminPermission]
    authentication_classes = [BearerAuthorization]

    def get_queryset(self):
        contractor_id = self.kwargs.get('contractor_id')
        return ServiceModel.objects.filter(contractor=contractor_id)


class ServiceRetrieveView(RetrieveAPIView):
    serializer_class = ServiceSerializer
    authentication_classes = [BearerAuthorization]
    queryset = ServiceModel.objects.all()


@api_view(['POST'])
@permission_classes([AdminPermission])
@authentication_classes([BearerAuthorization])
def service_designate(request: Request, **params):
    try:
        service = ServiceModel.objects.get(pk=params['service_id'])

        service.designed_in = date.today()
        service.assembler = UserModel.objects.get(request.data['assembler'])

        service.save()

        return Response(ServiceSerializer(service).data, 204)

    except UserModel.DoesNotExist:
        raise BadRequestError

    except ServiceModel.DoesNotExist:
        raise NotFound

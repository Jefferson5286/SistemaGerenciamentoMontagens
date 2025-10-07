from rest_framework.generics import RetrieveUpdateDestroyAPIView, ListCreateAPIView

from api.models import ContractorModel, SubContractorModel
from toolbox.pagination import BasePagination
from toolbox.permissions import AdminPermission
from api.serializers.contrector import ContractorModelSerializer, SubContractorSerializer
from toolbox.auth import BearerAuthorization


class ContractorListCreateView(ListCreateAPIView):
    authentication_classes = (BearerAuthorization,)
    permission_classes = (AdminPermission,)
    queryset = ContractorModel.objects.order_by('name')
    serializer_class = ContractorModelSerializer
    pagination_class = BasePagination


class ContractorDetailView(RetrieveUpdateDestroyAPIView):
    authentication_classes = (BearerAuthorization,)
    permission_classes = (AdminPermission,)
    queryset = ContractorModel.objects.all()
    serializer_class = ContractorModelSerializer
    http_method_names = ['get', 'patch', 'delete']


class SubContractorListCreateView(ListCreateAPIView):
    authentication_classes = [BearerAuthorization]
    permission_classes = [AdminPermission]
    serializer_class = SubContractorSerializer
    pagination_class = BasePagination

    def perform_create(self, serializer):
        parent_id = self.kwargs.get("parent")
        parent = ContractorModel.objects.get(pk=parent_id)
        serializer.save(parent=parent)

    def get_queryset(self):
        parent_id = self.kwargs.get("parent")
        return SubContractorModel.objects.filter(parent=parent_id).order_by('name')


class SubContractorDetailView(RetrieveUpdateDestroyAPIView):
    authentication_classes = [BearerAuthorization]
    permission_classes = [AdminPermission]
    serializer_class = SubContractorSerializer
    http_method_names = ['get', 'patch', 'delete']

    def get_queryset(self):
        parent_id = self.kwargs.get("parent")
        return SubContractorModel.objects.filter(parent=parent_id)

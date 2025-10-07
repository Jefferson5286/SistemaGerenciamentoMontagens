from rest_framework.serializers import *

from api.models import ServiceModel


class ServiceSerializer(ModelSerializer):
    id = IntegerField(read_only=True)
    designed_in = DateField(read_only=True)
    planned_for = DateField(read_only=True)
    assembler = PrimaryKeyRelatedField(read_only=True)
    geo_location = JSONField(required=False, default=list)

    class Meta:
        model = ServiceModel
        fields = '__all__'

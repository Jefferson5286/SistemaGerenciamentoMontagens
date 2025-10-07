from rest_framework import serializers

from api.models import ContractorModel, UserModel, SubContractorModel


class ContractorModelSerializer(serializers.ModelSerializer):
    manager = serializers.PrimaryKeyRelatedField(queryset=UserModel.objects.all(), required=False)
    id = serializers.IntegerField(read_only=True)

    class Meta:
        model = ContractorModel
        fields = '__all__'

    def create(self, validated_data):
        validated_data['manager'] = self.context['request'].user
        return super(ContractorModelSerializer, self).create(validated_data)


class SubContractorSerializer(serializers.ModelSerializer):
    parent = serializers.PrimaryKeyRelatedField(read_only=True)
    id = serializers.IntegerField(read_only=True)

    class Meta:
        model = SubContractorModel
        fields = '__all__'

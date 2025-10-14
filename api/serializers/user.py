from random import randint
from re import match

from api.models import UserModel
from toolbox.exceptions import ConflictObjectError

from rest_framework import serializers, validators, exceptions
from django.contrib.auth.hashers import make_password


class UserSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    name = serializers.CharField(max_length=255)
    email = serializers.EmailField()
    phone = serializers.CharField()
    pr = serializers.CharField(max_length=10, read_only=True)
    password = serializers.CharField(write_only=True)
    is_admin = serializers.BooleanField(read_only=True)

    def create(self, validated_data):
        if not match(r'^\d{11}$', validated_data['phone']):
            raise validators.ValidationError('The <phone> field must have at least 11 numeric digits')

        if UserModel.objects.filter(email=validated_data['email']).exists():
            raise ConflictObjectError()

        while True:
            pr = ''.join([str(randint(0, 9)) for _ in range(0, 10)])
            if not UserModel.objects.filter(pr=pr).exists():
                break

        user = UserModel.objects.create(
            name=validated_data['name'],
            phone=validated_data['phone'],
            email=validated_data['email'],
            pr=pr,
            password=make_password(validated_data['password']),
        )

        print(user.id)

        return user


class AuthSerializer(serializers.Serializer):
    password = serializers.CharField(required=True)
    pr = serializers.CharField(required=True)

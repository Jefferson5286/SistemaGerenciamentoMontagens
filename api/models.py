from datetime import timedelta, timezone, datetime

from django.db.models import *


def _default_expires_at():
    return datetime.now(timezone.utc) + timedelta(days=7)


class StatusEnum(TextChoices):
    completed = 'completed', 'Completed'
    pending = 'pending', 'Pending',
    waiting = 'waiting', 'Waiting'

    def __str__(self):
        return self.name


class UserModel(Model):
    name = CharField(max_length=255)
    email = EmailField()
    phone = CharField(max_length=11)
    pr = CharField(max_length=10, unique=True)
    password = TextField()

    is_admin = BooleanField(default=False)
    is_approved = BooleanField(default=False)


class ContractorModel(Model):
    name = TextField()
    phone = CharField(max_length=11)
    manager = ForeignKey('api.UserModel', related_name='contractors', on_delete=SET_NULL, null=True)

    def __str__(self):
        return self.name


class SubContractorModel(Model):
    name = TextField()
    phone = CharField(max_length=11)
    parent = ForeignKey('api.ContractorModel', on_delete=CASCADE, related_name='subcontractors')


class ServiceModel(Model):

    # Informações de serviço
    status = CharField(choices=StatusEnum, default=StatusEnum.pending)
    assembler = ForeignKey('api.UserModel', on_delete=SET_NULL, related_name='services', null=True)
    id_by_contractor = TextField()
    contractor = ForeignKey('api.SubContractorModel', on_delete=SET_NULL, related_name='services', null=True)

    # Informações sobre o produto
    name = TextField()
    description = TextField()
    type = TextField()
    price = FloatField()

    # Informações sobre o cliente
    client_name = CharField(max_length=255)
    phone_list = JSONField()
    address = TextField()
    geo_location = JSONField(default=list)

    # Informações sobre datas
    designed_in = DateField(blank=True, null=True)
    purchased_in = DateField()
    planned_for = DateField(blank=True, null=True)
    finished_in = DateField(blank=True, null=True)

    def __str__(self):
        return f'{self.id_by_contractor}'


class TokenBlackListModel(Model):
    registre = TextField()
    expires_at = DateTimeField(default=_default_expires_at)

from rest_framework.permissions import BasePermission

from toolbox.types import Request


class AdminPermission(BasePermission):
    def has_permission(self, request: Request, *args):
        return request.user.is_admin

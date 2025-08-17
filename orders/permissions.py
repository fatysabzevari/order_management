from rest_framework import permissions
from .models import Role

class IsManager(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and Role.objects.filter(user=request.user, role='manager').exists()

class IsOrderOwnerOrManager(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        return (request.user.is_authenticated and
                (obj.customer == request.user or Role.objects.filter(user=request.user, role='manager').exists()))
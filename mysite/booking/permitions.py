from rest_framework.permissions import BasePermission

class CheckRolePermission(BasePermission):
    def has_permission(self, request, view):
        return request.user.role_user == 'client'

class CreateHotelPermission(BasePermission):
    def has_permission(self, request, view):
        return request.user.role_user == 'owner'
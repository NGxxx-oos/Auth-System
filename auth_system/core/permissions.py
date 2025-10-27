from django.db import models
from .models import User, Permission

class PermissionChecker:
    @staticmethod
    def has_permission(user, resource_type, action, resource_id=None):
        """
        Проверяет, имеет ли пользователь право на выполнение действия над ресурсом
        """
        if user.is_superuser:
            return True
            
        return user.user_roles.filter(
            role__role_permissions__permission__resource_type=resource_type,
            role__role_permissions__permission__action=action
        ).filter(
            models.Q(role__role_permissions__permission__resource_id=resource_id) |
            models.Q(role__role_permissions__permission__resource_id__isnull=True)
        ).exists()

    @staticmethod
    def get_user_permissions(user):
        """
        Возвращает все разрешения пользователя
        """
        if user.is_superuser:
            return Permission.objects.all()
            
        return Permission.objects.filter(
            role_permissions__role__user_roles__user=user
        ).distinct()

    @staticmethod
    def get_user_roles(user):
        """
        Возвращает роли пользователя
        """
        return Role.objects.filter(user_roles__user=user)

    @staticmethod  
    def can_user_manage_resource(user, resource_type, resource_id=None):
        """
        Проверяет, может ли пользователь управлять ресурсом
        """
        return PermissionChecker.has_permission(user, resource_type, 'manage', resource_id)
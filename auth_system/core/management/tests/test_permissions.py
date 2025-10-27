from django.test import TestCase
from core.models import User, Role, Permission, UserRole, RolePermission
from core.permissions import PermissionChecker

class PermissionCheckerTest(TestCase):
    def setUp(self):
        self.user = User.objects.create(
            email='test@example.com',
            first_name='Test',
            last_name='User'
        )
        self.role = Role.objects.create(name='test_role')
        UserRole.objects.create(user=self.user, role=self.role)
        
        self.permission = Permission.objects.create(
            resource_type='project',
            action='read'
        )
        RolePermission.objects.create(role=self.role, permission=self.permission)

    def test_has_permission(self):
        self.assertTrue(
            PermissionChecker.has_permission(self.user, 'project', 'read')
        )
        self.assertFalse(
            PermissionChecker.has_permission(self.user, 'project', 'write')
        )

    def test_superuser_has_all_permissions(self):
        superuser = User.objects.create(
            email='super@example.com',
            first_name='Super',
            last_name='User',
            is_superuser=True
        )
        self.assertTrue(
            PermissionChecker.has_permission(superuser, 'any', 'any')
        )

    def test_get_user_permissions(self):
        permissions = PermissionChecker.get_user_permissions(self.user)
        self.assertEqual(permissions.count(), 1)
        self.assertEqual(permissions.first(), self.permission)
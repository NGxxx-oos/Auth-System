from django.test import TestCase
from core.models import User, Role, Permission

class UserModelTest(TestCase):
    def test_create_user(self):
        user = User.objects.create(
            email='test@example.com',
            first_name='Test',
            last_name='User'
        )
        user.set_password('test123')
        user.save()
        
        self.assertEqual(user.email, 'test@example.com')
        self.assertTrue(user.check_password('test123'))
        self.assertTrue(user.is_active)
        self.assertFalse(user.is_superuser)

    def test_user_token_generation(self):
        user = User.objects.create(
            email='test@example.com',
            first_name='Test',
            last_name='User'
        )
        user.set_password('test123')
        user.save()
        
        token = user.generate_token()
        self.assertIsNotNone(token)
        
        # Verify token
        verified_user = User.verify_token(token)
        self.assertEqual(verified_user, user)

    def test_soft_delete(self):
        user = User.objects.create(
            email='test@example.com',
            first_name='Test',
            last_name='User'
        )
        user.delete()
        
        self.assertFalse(user.is_active)
        self.assertIsNotNone(user.deleted_at)

class RoleModelTest(TestCase):
    def test_create_role(self):
        role = Role.objects.create(
            name='test_role',
            description='Test role description'
        )
        self.assertEqual(role.name, 'test_role')
        self.assertEqual(role.description, 'Test role description')

class PermissionModelTest(TestCase):
    def test_create_permission(self):
        permission = Permission.objects.create(
            resource_type='project',
            action='read',
            description='Read project permission'
        )
        self.assertEqual(permission.resource_type, 'project')
        self.assertEqual(permission.action, 'read')
        self.assertIsNone(permission.resource_id)
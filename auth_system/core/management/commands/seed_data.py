from django.core.management.base import BaseCommand
from core.models import User, Role, Permission, UserRole, RolePermission

class Command(BaseCommand):
    help = 'Seed initial data for authentication system'

    def handle(self, *args, **options):
        self.stdout.write('🌱 Seeding initial data...')

        # Создаем роли
        admin_role, _ = Role.objects.get_or_create(
            name='admin',
            defaults={'description': 'System administrator with full access'}
        )
        
        manager_role, _ = Role.objects.get_or_create(
            name='project_manager',
            defaults={'description': 'Can manage projects and tasks'}
        )
        
        developer_role, _ = Role.objects.get_or_create(
            name='developer',
            defaults={'description': 'Can work on assigned tasks'}
        )
        
        viewer_role, _ = Role.objects.get_or_create(
            name='viewer',
            defaults={'description': 'Read-only access'}
        )

        # Создаем разрешения
        permissions_data = [
            # Project permissions
            ('project', None, 'read', 'Read any project'),
            ('project', None, 'write', 'Create projects'),
            ('project', None, 'update', 'Update any project'),
            ('project', None, 'delete', 'Delete any project'),
            ('project', None, 'manage', 'Manage projects'),
            
            # Task permissions
            ('task', None, 'read', 'Read any task'),
            ('task', None, 'write', 'Create tasks'),
            ('task', None, 'update', 'Update any task'),
            ('task', None, 'delete', 'Delete any task'),
            ('task', None, 'manage', 'Manage tasks'),
            
            # Document permissions
            ('document', None, 'read', 'Read any document'),
            ('document', None, 'write', 'Create documents'),
            ('document', None, 'update', 'Update any document'),
            ('document', None, 'delete', 'Delete any document'),
            
            # User permissions
            ('user', None, 'read', 'Read user information'),
            ('user', None, 'manage', 'Manage users'),
        ]
        
        for resource_type, resource_id, action, description in permissions_data:
            permission, created = Permission.objects.get_or_create(
                resource_type=resource_type,
                resource_id=resource_id,
                action=action,
                defaults={'description': description}
            )
            if created:
                self.stdout.write(f'  Created permission: {permission}')

        # Назначаем разрешения ролям
        all_permissions = Permission.objects.all()
        
        # Admin gets all permissions
        for permission in all_permissions:
            RolePermission.objects.get_or_create(role=admin_role, permission=permission)
        
        # Manager gets project and task management permissions
        manager_permissions = Permission.objects.filter(
            resource_type__in=['project', 'task'],
            action__in=['read', 'write', 'update', 'manage']
        )
        for permission in manager_permissions:
            RolePermission.objects.get_or_create(role=manager_role, permission=permission)
        
        # Developer gets task permissions
        developer_permissions = Permission.objects.filter(
            resource_type='task',
            action__in=['read', 'write', 'update']
        )
        for permission in developer_permissions:
            RolePermission.objects.get_or_create(role=developer_role, permission=permission)
        
        # Developer also gets project read
        project_read = Permission.objects.get(resource_type='project', action='read')
        RolePermission.objects.get_or_create(role=developer_role, permission=project_read)
        
        # Viewer gets only read permissions
        viewer_permissions = Permission.objects.filter(action='read')
        for permission in viewer_permissions:
            RolePermission.objects.get_or_create(role=viewer_role, permission=permission)

        # Создаем тестовых пользователей
        admin_user, created = User.objects.get_or_create(
            email='admin@company.com',
            defaults={
                'first_name': 'Admin',
                'last_name': 'User',
                'is_superuser': True
            }
        )
        if created:
            admin_user.set_password('admin123')
            admin_user.save()
            self.stdout.write('  Created admin user: admin@company.com / admin123')

        manager_user, created = User.objects.get_or_create(
            email='manager@company.com',
            defaults={
                'first_name': 'Project',
                'last_name': 'Manager'
            }
        )
        if created:
            manager_user.set_password('manager123')
            manager_user.save()
            UserRole.objects.get_or_create(user=manager_user, role=manager_role)
            self.stdout.write('  Created manager user: manager@company.com / manager123')

        developer_user, created = User.objects.get_or_create(
            email='developer@company.com',
            defaults={
                'first_name': 'Software',
                'last_name': 'Developer'
            }
        )
        if created:
            developer_user.set_password('developer123')
            developer_user.save()
            UserRole.objects.get_or_create(user=developer_user, role=developer_role)
            self.stdout.write('  Created developer user: developer@company.com / developer123')

        viewer_user, created = User.objects.get_or_create(
            email='viewer@company.com',
            defaults={
                'first_name': 'Read',
                'last_name': 'Only'
            }
        )
        if created:
            viewer_user.set_password('viewer123')
            viewer_user.save()
            UserRole.objects.get_or_create(user=viewer_user, role=viewer_role)
            self.stdout.write('  Created viewer user: viewer@company.com / viewer123')

        self.stdout.write(
            self.style.SUCCESS('✅ Successfully seeded all test data!')
        )
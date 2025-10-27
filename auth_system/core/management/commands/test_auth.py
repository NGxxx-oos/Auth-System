from django.core.management.base import BaseCommand
from core.models import User
from core.permissions import PermissionChecker

class Command(BaseCommand):
    help = 'Test authentication and permissions system'

    def handle(self, *args, **options):
        self.stdout.write('🔐 Testing authentication system...')
        
        # Test users
        try:
            admin = User.objects.get(email='admin@company.com')
            manager = User.objects.get(email='manager@company.com')
            developer = User.objects.get(email='developer@company.com')
            viewer = User.objects.get(email='viewer@company.com')
            
            self.stdout.write(
                self.style.SUCCESS('✅ Test users found')
            )
            
            # Test permissions
            self.stdout.write('\n🔍 Testing permissions:')
            
            tests = [
                (admin, 'project', 'read', True, 'Admin should read projects'),
                (admin, 'project', 'delete', True, 'Admin should delete projects'),
                (manager, 'project', 'write', True, 'Manager should create projects'),
                (manager, 'project', 'delete', False, 'Manager should NOT delete projects'),
                (developer, 'task', 'write', True, 'Developer should create tasks'),
                (developer, 'project', 'write', False, 'Developer should NOT create projects'),
                (viewer, 'project', 'read', True, 'Viewer should read projects'),
                (viewer, 'project', 'write', False, 'Viewer should NOT create projects'),
            ]
            
            all_passed = True
            for user, resource, action, expected, description in tests:
                result = PermissionChecker.has_permission(user, resource, action)
                status = '✅' if result == expected else '❌'
                self.stdout.write(f'  {status} {description}: {result}')
                if result != expected:
                    all_passed = False
            
            if all_passed:
                self.stdout.write(
                    self.style.SUCCESS('\n🎉 All permission tests passed!')
                )
            else:
                self.stdout.write(
                    self.style.ERROR('\n💥 Some permission tests failed!')
                )
            
        except User.DoesNotExist as e:
            self.stdout.write(
                self.style.ERROR('❌ Test users not found. Run seed_data first.')
            )
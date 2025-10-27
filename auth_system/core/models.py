from django.db import models
from django.contrib.auth.hashers import make_password, check_password
import jwt
from datetime import datetime, timedelta
from django.conf import settings
from django.utils import timezone

class BaseModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        abstract = True

class User(BaseModel):
    email = models.EmailField(unique=True)
    password_hash = models.CharField(max_length=255)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    patronymic = models.CharField(max_length=100, blank=True, null=True)
    is_active = models.BooleanField(default=True)
    is_superuser = models.BooleanField(default=False)
    deleted_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = 'users'
        indexes = [
            models.Index(fields=['email']),
            models.Index(fields=['is_active']),
        ]

    def __str__(self):
        return f"{self.email} ({self.first_name} {self.last_name})"

    def set_password(self, raw_password):
        self.password_hash = make_password(raw_password)

    def check_password(self, raw_password):
        return check_password(raw_password, self.password_hash)

    def generate_token(self):
        payload = {
            'user_id': self.id,
            'email': self.email,
            'exp': datetime.utcnow() + timedelta(days=7),
            'iat': datetime.utcnow()
        }
        return jwt.encode(payload, settings.SECRET_KEY, algorithm='HS256')

    @staticmethod
    def verify_token(token):
        try:
            payload = jwt.decode(token, settings.SECRET_KEY, algorithms=['HS256'])
            return User.objects.get(id=payload['user_id'], is_active=True)
        except (jwt.ExpiredSignatureError, jwt.InvalidTokenError, User.DoesNotExist):
            return None

    def delete(self, using=None, keep_parents=False):
        """Мягкое удаление"""
        self.is_active = False
        self.deleted_at = timezone.now()
        self.save()

class Role(BaseModel):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)

    class Meta:
        db_table = 'roles'

    def __str__(self):
        return self.name

class UserRole(BaseModel):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='user_roles')
    role = models.ForeignKey(Role, on_delete=models.CASCADE)

    class Meta:
        db_table = 'user_roles'
        unique_together = ('user', 'role')

    def __str__(self):
        return f"{self.user.email} - {self.role.name}"

class Permission(BaseModel):
    RESOURCE_TYPES = [
        ('project', 'Project'),
        ('task', 'Task'),
        ('document', 'Document'),
        ('user', 'User'),
    ]
    
    ACTIONS = [
        ('read', 'Read'),
        ('write', 'Write'),
        ('update', 'Update'),
        ('delete', 'Delete'),
        ('manage', 'Manage'),
    ]
    
    resource_type = models.CharField(max_length=50, choices=RESOURCE_TYPES)
    resource_id = models.IntegerField(null=True, blank=True)
    action = models.CharField(max_length=50, choices=ACTIONS)
    description = models.TextField(blank=True)

    class Meta:
        db_table = 'permissions'
        indexes = [
            models.Index(fields=['resource_type', 'resource_id']),
        ]

    def __str__(self):
        resource = f"{self.resource_type}"
        if self.resource_id:
            resource += f":{self.resource_id}"
        return f"{resource} - {self.action}"

class RolePermission(BaseModel):
    role = models.ForeignKey(Role, on_delete=models.CASCADE, related_name='role_permissions')
    permission = models.ForeignKey(Permission, on_delete=models.CASCADE)

    class Meta:
        db_table = 'role_permissions'
        unique_together = ('role', 'permission')

    def __str__(self):
        return f"{self.role.name} - {self.permission}"
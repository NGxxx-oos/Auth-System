from functools import wraps
from rest_framework.response import Response
from rest_framework import status
from .models import User
from .permissions import PermissionChecker

def get_current_user(request):
    """
    Извлекает пользователя из JWT токена
    """
    auth_header = request.headers.get('Authorization')
    if not auth_header or not auth_header.startswith('Bearer '):
        return None
    
    token = auth_header.split(' ')[1]
    return User.verify_token(token)

def login_required(view_func):
    """
    Декоратор для проверки аутентификации
    """
    @wraps(view_func)
    def wrapped_view(request, *args, **kwargs):
        user = get_current_user(request)
        if not user:
            return Response(
                {'error': 'Authentication required', 'code': 'UNAUTHORIZED'}, 
                status=status.HTTP_401_UNAUTHORIZED
            )
        request.user = user
        return view_func(request, *args, **kwargs)
    return wrapped_view

def permission_required(resource_type, action, resource_id_param=None):
    """
    Декоратор для проверки прав доступа
    """
    def decorator(view_func):
        @wraps(view_func)
        @login_required
        def wrapped_view(request, *args, **kwargs):
            user = request.user
            
            # Определяем resource_id
            resource_id = None
            if resource_id_param:
                resource_id = kwargs.get(resource_id_param)
            elif 'pk' in kwargs:
                resource_id = kwargs['pk']
            elif 'id' in kwargs:
                resource_id = kwargs['id']
            
            if not PermissionChecker.has_permission(user, resource_type, action, resource_id):
                return Response(
                    {
                        'error': 'Permission denied',
                        'code': 'FORBIDDEN',
                        'details': f'Required: {action} on {resource_type}'
                    }, 
                    status=status.HTTP_403_FORBIDDEN
                )
            
            return view_func(request, *args, **kwargs)
        return wrapped_view
    return decorator

def admin_required(view_func):
    """
    Декоратор для проверки прав администратора
    """
    @wraps(view_func)
    @login_required
    def wrapped_view(request, *args, **kwargs):
        if not request.user.is_superuser:
            return Response(
                {'error': 'Admin access required', 'code': 'ADMIN_REQUIRED'}, 
                status=status.HTTP_403_FORBIDDEN
            )
        return view_func(request, *args, **kwargs)
    return wrapped_view
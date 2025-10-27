from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.db import transaction
from django.utils import timezone

from .models import User, UserRole, Role, Permission, RolePermission
from .serializers import (
    UserRegistrationSerializer, UserLoginSerializer, UserUpdateSerializer,
    UserProfileSerializer, RoleSerializer, PermissionSerializer,
    UserRoleSerializer, RolePermissionSerializer
)
from .auth_decorators import login_required, admin_required, permission_required
from .permissions import PermissionChecker

# Authentication Views
@api_view(['POST'])
def register(request):
    serializer = UserRegistrationSerializer(data=request.data)
    if serializer.is_valid():
        user = serializer.save()
        return Response({
            'message': 'User registered successfully',
            'user_id': user.id
        }, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
def login(request):
    serializer = UserLoginSerializer(data=request.data)
    if serializer.is_valid():
        email = serializer.validated_data['email']
        password = serializer.validated_data['password']
        
        try:
            user = User.objects.get(email=email, is_active=True)
            if user.check_password(password):
                token = user.generate_token()
                return Response({
                    'token': token,
                    'user': UserProfileSerializer(user).data
                })
        except User.DoesNotExist:
            pass
        
        return Response(
            {'error': 'Invalid credentials'}, 
            status=status.HTTP_401_UNAUTHORIZED
        )
    
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
@login_required
def logout(request):
    return Response({'message': 'Logged out successfully'})

@api_view(['GET'])
@login_required
def get_profile(request):
    serializer = UserProfileSerializer(request.user)
    return Response(serializer.data)

@api_view(['PUT'])
@login_required
def update_profile(request):
    user = request.user
    serializer = UserUpdateSerializer(user, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response({'message': 'Profile updated successfully'})
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['DELETE'])
@login_required
def delete_account(request):
    user = request.user
    user.is_active = False
    user.deleted_at = timezone.now()
    user.save()
    return Response({'message': 'Account deleted successfully'})

# Permission Info
@api_view(['GET'])
@login_required
def my_permissions(request):
    user = request.user
    permissions = PermissionChecker.get_user_permissions(user)
    roles = PermissionChecker.get_user_roles(user)
    
    return Response({
        'user': UserProfileSerializer(user).data,
        'roles': [role.name for role in roles],
        'permissions': PermissionSerializer(permissions, many=True).data
    })

# Admin Management Views
@api_view(['GET', 'POST'])
@admin_required
def role_list(request):
    if request.method == 'GET':
        roles = Role.objects.all()
        serializer = RoleSerializer(roles, many=True)
        return Response(serializer.data)
    
    elif request.method == 'POST':
        serializer = RoleSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
@admin_required
def role_detail(request, pk):
    try:
        role = Role.objects.get(pk=pk)
        serializer = RoleSerializer(role)
        return Response(serializer.data)
    except Role.DoesNotExist:
        return Response({'error': 'Role not found'}, status=status.HTTP_404_NOT_FOUND)

@api_view(['GET', 'POST'])
@admin_required
def permission_list(request):
    if request.method == 'GET':
        permissions = Permission.objects.all()
        serializer = PermissionSerializer(permissions, many=True)
        return Response(serializer.data)
    
    elif request.method == 'POST':
        serializer = PermissionSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET', 'POST'])
@admin_required
def user_role_management(request, user_id):
    if request.method == 'GET':
        user_roles = UserRole.objects.filter(user_id=user_id)
        serializer = UserRoleSerializer(user_roles, many=True)
        return Response(serializer.data)
    
    elif request.method == 'POST':
        role_id = request.data.get('role_id')
        if not role_id:
            return Response(
                {'error': 'role_id is required'}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            user = User.objects.get(id=user_id, is_active=True)
            role = Role.objects.get(id=role_id)
        except (User.DoesNotExist, Role.DoesNotExist):
            return Response(
                {'error': 'User or Role not found'}, 
                status=status.HTTP_404_NOT_FOUND
            )
        
        user_role, created = UserRole.objects.get_or_create(
            user=user,
            role=role
        )
        
        if created:
            serializer = UserRoleSerializer(user_role)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        else:
            return Response(
                {'error': 'Role already assigned to user'}, 
                status=status.HTTP_400_BAD_REQUEST
            )

@api_view(['DELETE'])
@admin_required
def user_role_detail(request, user_id, role_id):
    try:
        user_role = UserRole.objects.get(user_id=user_id, role_id=role_id)
        user_role.delete()
        return Response({'message': 'Role removed from user'})
    except UserRole.DoesNotExist:
        return Response({'error': 'Role assignment not found'}, status=status.HTTP_404_NOT_FOUND)

@api_view(['GET', 'POST'])
@admin_required
def role_permission_management(request, role_id):
    if request.method == 'GET':
        role_permissions = RolePermission.objects.filter(role_id=role_id)
        serializer = RolePermissionSerializer(role_permissions, many=True)
        return Response(serializer.data)
    
    elif request.method == 'POST':
        permission_id = request.data.get('permission_id')
        if not permission_id:
            return Response(
                {'error': 'permission_id is required'}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            role = Role.objects.get(id=role_id)
            permission = Permission.objects.get(id=permission_id)
        except (Role.DoesNotExist, Permission.DoesNotExist):
            return Response(
                {'error': 'Role or Permission not found'}, 
                status=status.HTTP_404_NOT_FOUND
            )
        
        role_permission, created = RolePermission.objects.get_or_create(
            role=role,
            permission=permission
        )
        
        if created:
            serializer = RolePermissionSerializer(role_permission)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        else:
            return Response(
                {'error': 'Permission already assigned to role'}, 
                status=status.HTTP_400_BAD_REQUEST
            )

@api_view(['DELETE'])
@admin_required
def role_permission_detail(request, role_id, permission_id):
    try:
        role_permission = RolePermission.objects.get(role_id=role_id, permission_id=permission_id)
        role_permission.delete()
        return Response({'message': 'Permission removed from role'})
    except RolePermission.DoesNotExist:
        return Response({'error': 'Permission assignment not found'}, status=status.HTTP_404_NOT_FOUND)
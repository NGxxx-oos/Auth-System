from django.urls import path
from . import views

urlpatterns = [
    # Аутентификация
    path('register/', views.register, name='register'),
    path('login/', views.login, name='login'),
    path('logout/', views.logout, name='logout'),
    path('profile/', views.get_profile, name='get-profile'),
    path('profile/update/', views.update_profile, name='update-profile'),
    path('profile/delete/', views.delete_account, name='delete-account'),
    
    # Информация о правах
    path('me/permissions/', views.my_permissions, name='my-permissions'),
    
    # Управление доступом (admin only)
    path('admin/roles/', views.role_list, name='role-list'),
    path('admin/roles/<int:pk>/', views.role_detail, name='role-detail'),
    path('admin/permissions/', views.permission_list, name='permission-list'),
    path('admin/users/<int:user_id>/roles/', views.user_role_management, name='user-roles'),
    path('admin/users/<int:user_id>/roles/<int:role_id>/', views.user_role_detail, name='user-role-detail'),
    path('admin/roles/<int:role_id>/permissions/', views.role_permission_management, name='role-permissions'),
    path('admin/roles/<int:role_id>/permissions/<int:permission_id>/', views.role_permission_detail, name='role-permission-detail'),
]
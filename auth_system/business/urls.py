from django.urls import path
from . import views

urlpatterns = [
    path('projects/', views.project_list, name='project-list'),
    path('projects/<int:pk>/', views.project_detail, name='project-detail'),
    path('projects/create/', views.project_create, name='project-create'),
    path('projects/<int:pk>/update/', views.project_update, name='project-update'),
    path('projects/<int:pk>/delete/', views.project_delete, name='project-delete'),
    
    path('tasks/', views.task_list, name='task-list'),
    path('tasks/<int:pk>/', views.task_detail, name='task-detail'),
    path('tasks/create/', views.task_create, name='task-create'),
    
    path('documents/', views.document_list, name='document-list'),
]
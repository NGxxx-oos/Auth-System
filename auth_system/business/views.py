from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from core.auth_decorators import permission_required
from .mock_data import PROJECTS, TASKS, DOCUMENTS

@api_view(['GET'])
@permission_required('project', 'read')
def project_list(request):
    return Response({
        'count': len(PROJECTS),
        'results': PROJECTS
    })

@api_view(['GET'])
@permission_required('project', 'read')
def project_detail(request, pk):
    try:
        project = next(p for p in PROJECTS if p['id'] == int(pk))
        return Response(project)
    except StopIteration:
        return Response({'error': 'Project not found'}, status=status.HTTP_404_NOT_FOUND)

@api_view(['POST'])
@permission_required('project', 'write')
def project_create(request):
    new_id = max(p['id'] for p in PROJECTS) + 1
    new_project = {
        'id': new_id,
        'name': request.data.get('name'),
        'description': request.data.get('description', ''),
        'status': 'active',
        'created_by': request.user.email,
        'created_at': '2024-01-01'  # In real app, use current date
    }
    PROJECTS.append(new_project)
    return Response(new_project, status=status.HTTP_201_CREATED)

@api_view(['PUT'])
@permission_required('project', 'update')
def project_update(request, pk):
    try:
        project = next(p for p in PROJECTS if p['id'] == int(pk))
        project['name'] = request.data.get('name', project['name'])
        project['description'] = request.data.get('description', project['description'])
        project['status'] = request.data.get('status', project['status'])
        return Response(project)
    except StopIteration:
        return Response({'error': 'Project not found'}, status=status.HTTP_404_NOT_FOUND)

@api_view(['DELETE'])
@permission_required('project', 'delete')
def project_delete(request, pk):
    try:
        global PROJECTS
        PROJECTS = [p for p in PROJECTS if p['id'] != int(pk)]
        return Response({'message': 'Project deleted successfully'})
    except:
        return Response({'error': 'Project not found'}, status=status.HTTP_404_NOT_FOUND)

@api_view(['GET'])
@permission_required('task', 'read')
def task_list(request):
    project_id = request.GET.get('project_id')
    tasks = TASKS
    if project_id:
        tasks = [t for t in TASKS if t['project_id'] == int(project_id)]
    
    return Response({
        'count': len(tasks),
        'results': tasks
    })

@api_view(['GET'])
@permission_required('task', 'read')
def task_detail(request, pk):
    try:
        task = next(t for t in TASKS if t['id'] == int(pk))
        return Response(task)
    except StopIteration:
        return Response({'error': 'Task not found'}, status=status.HTTP_404_NOT_FOUND)

@api_view(['POST'])
@permission_required('task', 'write')
def task_create(request):
    new_id = max(t['id'] for t in TASKS) + 1
    new_task = {
        'id': new_id,
        'title': request.data.get('title'),
        'project_id': request.data.get('project_id'),
        'status': 'todo',
        'assigned_to': request.user.email,
        'priority': request.data.get('priority', 'medium')
    }
    TASKS.append(new_task)
    return Response(new_task, status=status.HTTP_201_CREATED)

@api_view(['GET'])
@permission_required('document', 'read')
def document_list(request):
    return Response({
        'count': len(DOCUMENTS),
        'results': DOCUMENTS
    })
PROJECTS = [
    {
        'id': 1, 
        'name': 'Project Alpha', 
        'description': 'Main company project for new product development',
        'status': 'active',
        'created_by': 'admin@company.com',
        'created_at': '2024-01-15'
    },
    {
        'id': 2, 
        'name': 'Project Beta', 
        'description': 'Internal tools development and optimization',
        'status': 'active', 
        'created_by': 'manager@company.com',
        'created_at': '2024-02-01'
    },
    {
        'id': 3, 
        'name': 'Project Gamma', 
        'description': 'Client portal and dashboard development',
        'status': 'completed',
        'created_by': 'admin@company.com',
        'created_at': '2024-01-10'
    },
]

TASKS = [
    {
        'id': 1, 
        'title': 'Design database schema', 
        'project_id': 1, 
        'status': 'completed',
        'assigned_to': 'developer@company.com',
        'priority': 'high'
    },
    {
        'id': 2, 
        'title': 'Implement authentication system', 
        'project_id': 1, 
        'status': 'in_progress',
        'assigned_to': 'developer@company.com',
        'priority': 'high'
    },
    {
        'id': 3, 
        'title': 'Write API documentation', 
        'project_id': 1, 
        'status': 'todo',
        'assigned_to': 'developer@company.com', 
        'priority': 'medium'
    },
    {
        'id': 4, 
        'title': 'Setup development environment', 
        'project_id': 2, 
        'status': 'completed',
        'assigned_to': 'manager@company.com',
        'priority': 'medium'
    },
    {
        'id': 5, 
        'title': 'Create admin dashboard', 
        'project_id': 2, 
        'status': 'in_progress',
        'assigned_to': 'developer@company.com',
        'priority': 'high'
    },
]

DOCUMENTS = [
    {
        'id': 1, 
        'title': 'Technical Requirements Specification', 
        'project_id': 1, 
        'type': 'requirements',
        'author': 'admin@company.com',
        'created_at': '2024-01-16'
    },
    {
        'id': 2, 
        'title': 'API Specification v1.0', 
        'project_id': 1, 
        'type': 'api_docs',
        'author': 'developer@company.com',
        'created_at': '2024-01-20'
    },
    {
        'id': 3, 
        'title': 'User Manual and Guide', 
        'project_id': 2, 
        'type': 'documentation',
        'author': 'manager@company.com',
        'created_at': '2024-02-05'
    },
]
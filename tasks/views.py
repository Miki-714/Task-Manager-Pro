import json
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import get_user_model
from django.db.models import Count
from .models import Task
from django.contrib import messages

User = get_user_model()

@login_required
def dashboard(request):
    if request.user.is_staff:
        users = User.objects.filter(is_staff=False, is_active=True)
        all_tasks = Task.objects.filter(is_deleted=False).order_by('-created_at')
        
        # 1. Bar Chart Data (Status Distribution)
        status_counts = all_tasks.values('status').annotate(total=Count('id'))
        bar_data = {
            'labels': [item['status'].replace('_', ' ').title() for item in status_counts],
            'values': [item['total'] for item in status_counts]
        }

        # 2. Line Chart Data (Simulated Productivity Trend)
        # In a real app, you'd group by created_at. Here is a placeholder:
        line_data = {
            'labels': ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'],
            'values': [5, 10, 8, 15, 12, 20, 18]
        }

        return render(request, 'tasks/admin_dashboard.html', {
            'users': users,
            'tasks': all_tasks[:6],
            'stats': {
                'completed': all_tasks.filter(status='completed').count(),
                'inprogress': all_tasks.filter(status='in_progress').count(),
                'todo': all_tasks.filter(status='todo').count(),
                'total': all_tasks.count()
            },
            # We pass these as JSON strings so JS can read them easily
            'bar_data_json': json.dumps(bar_data),
            'line_data_json': json.dumps(line_data),
        })
        
@login_required
def task_list(request):
    """The missing function that caused your error"""
    if request.user.is_staff:
        tasks = Task.objects.filter(is_deleted=False).order_by('-created_at')
    else:
        tasks = Task.objects.filter(assigned_to=request.user, is_deleted=False).order_by('-created_at')
    
    return render(request, 'tasks/task_list.html', {'tasks': tasks})

@login_required
def task_create_or_edit(request, pk=None):
    task = get_object_or_404(Task, pk=pk) if pk else None
    
    # Security: If a regular user tries to "Create" (no pk), send them away
    if not pk and not request.user.is_staff:
        return redirect('dashboard')

    if request.method == "POST":
        status = request.POST.get('status', 'todo')
        
        if task:
            # COMMON ACTION: Both Admin and User can change status
            task.status = status
            
            # ADMIN ONLY: Only staff can change these fields
            if request.user.is_staff:
                task.title = request.POST.get('title')
                task.description = request.POST.get('description')
                task.assigned_to_id = request.POST.get('assigned_to')
            
            task.save()
        else:
            # CREATE LOGIC: Only happens for Staff
            if request.user.is_staff:
                Task.objects.create(
                    title=request.POST.get('title'),
                    description=request.POST.get('description'),
                    status=status,
                    assigned_to_id=request.POST.get('assigned_to')
                )
        return redirect('task_list')
    
    users = User.objects.all()
    return render(request, 'tasks/task_form.html', {'task': task, 'users': users})
@login_required
def soft_delete_task(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.is_deleted = True
    task.save()
    return redirect('task_list')

@login_required
def update_progress(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == "POST":
        task.status = request.POST.get('status')
        task.save()
    return redirect('dashboard')

@login_required
def archive_user(request, pk):
    if request.user.is_staff:
        user_to_archive = get_object_or_404(User, pk=pk)
        user_to_archive.is_active = False
        user_to_archive.save()
    return redirect('dashboard')

@login_required
def archive_list(request):
    """Displays all soft-deleted tasks and inactive users"""
    if not request.user.is_staff:
        return redirect('dashboard')
        
    archived_tasks = Task.objects.filter(is_deleted=True)
    # is_active=False is essentially 'archived' for Django Users
    archived_users = User.objects.filter(is_active=False)
    
    return render(request, 'tasks/archive_list.html', {
        'archived_tasks': archived_tasks,
        'archived_users': archived_users
    })

@login_required
def restore_task(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.is_deleted = False
    task.save()
    return redirect('archive_list')

@login_required
def permanent_delete_task(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.delete() # This permanently removes the row from the database
    return redirect('archive_list')

@login_required
def restore_user(request, pk):
    user_to_restore = get_object_or_404(User, pk=pk)
    user_to_restore.is_active = True
    user_to_restore.save()
    return redirect('archive_list')

@login_required
def permanent_delete_user(request, pk):
    if not request.user.is_staff:
        return redirect('dashboard')
    user_to_del = get_object_or_404(User, pk=pk)
    user_to_del.delete()
    return redirect('archive_list')    

@login_required
def edit_profile(request):
    if request.method == "POST":
        user = request.user
        # Update user attributes
        user.first_name = request.POST.get('first_name')
        user.last_name = request.POST.get('last_name')
        user.email = request.POST.get('email')
        
        # Simple validation check
        if user.email:
            user.save()
            messages.success(request, "Profile updated successfully!")
            return redirect('dashboard')
        else:
            messages.error(request, "Email is required.")
            
    return render(request, 'registration/edit_profile.html')    
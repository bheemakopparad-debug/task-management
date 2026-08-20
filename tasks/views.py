from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from django.views.decorators.http import require_http_methods
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import Task
from .serializers import TaskSerializer, UserSerializer


# ============ AUTHENTICATION VIEWS ============

def register(request):
    """Handle user registration"""
    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        email = request.POST.get("email", "").strip()
        password = request.POST.get("password", "")
        confirm_password = request.POST.get("confirm_password", "")

        if not username or not email or not password:
            messages.error(request, "All fields are required.")
            return redirect("register")

        if password != confirm_password:
            messages.error(request, "Passwords do not match.")
            return redirect("register")

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists.")
            return redirect("register")

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already registered.")
            return redirect("register")

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        messages.success(request, "Registration successful! Please log in.")
        return redirect("login")

    return render(request, 'tasks/register.html')


def login_view(request):
    """Handle user login"""
    if request.user.is_authenticated:
        return redirect("dashboard")
    
    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "")

        if not username or not password:
            messages.error(request, "Username and password are required.")
            return redirect("login")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            messages.success(request, f"Welcome back, {username}!")
            return redirect("dashboard")
        else:
            messages.error(request, "Invalid username or password.")

    return render(request, 'tasks/login.html')


@login_required(login_url='login')
def logout_view(request):
    """Handle user logout"""
    logout(request)
    messages.success(request, "You have been logged out successfully.")
    return redirect("login")


# ============ TASK MANAGEMENT VIEWS ============

@login_required(login_url='login')
def dashboard(request):
    """Display user's tasks dashboard"""
    all_tasks = Task.objects.filter(user=request.user).order_by('-created_at')
    status_filter = request.GET.get('status')
    tasks = all_tasks
    
    if status_filter:
        tasks = tasks.filter(status=status_filter)

    today = timezone.localdate()
    overdue_tasks = all_tasks.filter(due_date__lt=today).exclude(status='completed')
    upcoming_tasks = all_tasks.filter(due_date__gte=today).order_by('due_date')[:5]
    
    context = {
        'tasks': tasks,
        'all_tasks_count': all_tasks.count(),
        'completed_count': all_tasks.filter(status='completed').count(),
        'in_progress_count': all_tasks.filter(status='in_progress').count(),
        'pending_count': all_tasks.filter(status='pending').count(),
        'overdue_count': overdue_tasks.count(),
        'upcoming_tasks': upcoming_tasks,
        'status_choices': Task.STATUS_CHOICES,
        'selected_status': status_filter,
    }
    return render(request, 'tasks/dashboard.html', context)


@login_required(login_url='login')
def create_task(request):
    """Create a new task"""
    if request.method == "POST":
        title = request.POST.get("title", "").strip()
        description = request.POST.get("description", "").strip()
        due_date = request.POST.get("due_date", None)
        status = request.POST.get("status", "pending")

        if not title:
            messages.error(request, "Task title is required.")
            return redirect("create_task")

        Task.objects.create(
            user=request.user,
            title=title,
            description=description,
            due_date=due_date if due_date else None,
            status=status
        )

        messages.success(request, "Task created successfully!")
        return redirect("dashboard")

    context = {
        'status_choices': Task.STATUS_CHOICES,
    }
    return render(request, 'tasks/create_task.html', context)


@login_required(login_url='login')
def update_task(request, task_id):
    """Update an existing task"""
    task = get_object_or_404(Task, id=task_id, user=request.user)

    if request.method == "POST":
        title = request.POST.get("title", "").strip()
        description = request.POST.get("description", "").strip()
        due_date = request.POST.get("due_date", None)
        status = request.POST.get("status", "pending")

        if not title:
            messages.error(request, "Task title is required.")
            return redirect("update_task", task_id=task_id)

        task.title = title
        task.description = description
        task.due_date = due_date if due_date else None
        task.status = status
        task.save()

        messages.success(request, "Task updated successfully!")
        return redirect("dashboard")

    context = {
        'task': task,
        'status_choices': Task.STATUS_CHOICES,
    }
    return render(request, 'tasks/update_task.html', context)


@login_required(login_url='login')
def delete_task(request, task_id):
    """Delete a task"""
    task = get_object_or_404(Task, id=task_id, user=request.user)

    if request.method == "POST":
        task.delete()
        messages.success(request, "Task deleted successfully!")
        return redirect("dashboard")

    context = {'task': task}
    return render(request, 'tasks/confirm_delete.html', context)


@login_required(login_url='login')
def task_detail(request, task_id):
    """View task details"""
    task = get_object_or_404(Task, id=task_id, user=request.user)
    context = {'task': task}
    return render(request, 'tasks/task_detail.html', context)


# ============ REST API VIEWSETS ============

class TaskViewSet(viewsets.ModelViewSet):
    """
    API endpoint for Task CRUD operations.
    Only shows tasks for authenticated user.
    """
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        """Return only tasks for the authenticated user"""
        return Task.objects.filter(user=self.request.user).order_by('-created_at')

    def perform_create(self, serializer):
        """Automatically set user to authenticated user"""
        serializer.save(user=self.request.user)

    @action(detail=False, methods=['get'])
    def by_status(self, request):
        """Get tasks filtered by status"""
        status = request.query_params.get('status')
        if not status:
            return Response(
                {'error': 'status parameter is required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        tasks = self.get_queryset().filter(status=status)
        serializer = self.get_serializer(tasks, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['patch'])
    def update_status(self, request, pk=None):
        """Update only task status"""
        task = self.get_object()
        new_status = request.data.get('status')
        
        if new_status not in dict(Task.STATUS_CHOICES):
            return Response(
                {'error': 'Invalid status'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        task.status = new_status
        task.save()
        serializer = self.get_serializer(task)
        return Response(serializer.data)


class UserViewSet(viewsets.ViewSet):
    """
    API endpoint for user information.
    """
    permission_classes = [IsAuthenticated]

    def list(self, request):
        """Get current user info"""
        serializer = UserSerializer(request.user)
        return Response(serializer.data)
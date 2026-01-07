from django.shortcuts import render,redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import ProjectForm, TaskForm
from .models import Project, Task

def project_view(request):
    if request.user.is_authenticated:
        projects = Project.objects.filter(owner=request.user).order_by("-updated_at")
    else:
        projects = Project.objects.none()
    return render(request, 'projects/project_view.html', {"projects":projects})

@login_required
def create_project(request):
    if request.method == "POST":
        form = ProjectForm(request.POST)
        if form.is_valid():
            project = form.save(commit=False)
            project.owner = request.user
            project.save()
            messages.success(request, " New project created!")
            return redirect("projects:list")
    else:
        form = ProjectForm()
    return render(request, 'projects/create_project.html', {"form": form})

@login_required
def delete_project(request, project_id):
    if request.method == "POST":
        get_object_or_404(Project, id=project_id, owner=request.user).delete()
    messages.success(request, " Project deleted successfully!")
    return redirect("projects:list")

@login_required
def edit_project(request, project_id):
    project = get_object_or_404(Project, id=project_id, owner=request.user)
    if request.method == "GET":
        form = ProjectForm(instance=project)
    else:
        form = ProjectForm(request.POST, instance=project) 
        if form.is_valid():
            form.save()
            messages.success(request, " Project updated successfully!")
            return redirect("projects:list")
    return render(request, 'projects/edit_projects.html', {"form": form})

@login_required
def project_detail(request, project_id):
    project = get_object_or_404(Project, id=project_id, owner=request.user)
    tasks = Task.objects.filter(project=project_id) 
    return render(request, 'projects/project_detail.html', {"project":project, "tasks": tasks})

@login_required
def add_task(request, project_id):
    project = get_object_or_404(Project, id=project_id, owner=request.user)
    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.project = project
            task.save()
            messages.success(request, " New task added!")
            return redirect("projects:detail", project_id=project_id)
    else:
        form = TaskForm()
    return render(request, 'projects/add_task.html', {"form": form, "project":project})

@login_required
def toggle_task(request, project_id,task_id):
    project = get_object_or_404(Project, id=project_id, owner=request.user)
    task = get_object_or_404(Task, id=task_id, project=project)

    task.completed = not task.completed
    task.save()    

    return redirect("projects:detail", project_id=project_id)
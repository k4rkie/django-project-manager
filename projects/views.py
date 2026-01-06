from django.shortcuts import render,redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import ProjectForm
from .models import Project

def project_view(request):
    if request.user.is_authenticated:
        projects = Project.objects.filter(owner=request.user)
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
            return redirect("projects:list")
    return render(request, 'projects/edit_projects.html', {"form": form})

@login_required
def project_detail(request, project_id):
    project = get_object_or_404(Project, id=project_id, owner=request.user)
    return render(request, 'projects/project_detail.html', {"project":project})
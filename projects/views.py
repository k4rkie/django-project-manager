from django.shortcuts import render,redirect
from .forms import ProjectForm
from .models import Project

def project_view(request):
    if request.user.is_authenticated:
        projects = Project.objects.filter(owner=request.user)
    else:
        projects = Project.objects.none()
    return render(request, 'projects/project_view.html', {"projects":projects})

def create_project(request):
    if request.method == "POST":
        form = ProjectForm(request.POST)
        if form.is_valid():
            project = form.save(commit=False)
            project.owner = request.user
            project.save()
            return redirect("projects:list")
    else:
        form = ProjectForm()
    return render(request, 'projects/create_project.html', {"form": form})

def delete_project(request, project_id):
    if request.method == "POST":
        Project.objects.get(id=project_id).delete()
    return redirect("projects:list")


def edit_project(request, project_id):
    project = Project.objects.get(id=project_id)
    if request.method == "GET":
        form = ProjectForm(instance=project)
    else:
        form = ProjectForm(request.POST, instance=project) 
        if form.is_valid():
            form.save()
            return redirect("projects:list")
    return render(request, 'projects/edit_projects.html', {"form": form})
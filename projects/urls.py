from django.urls import path
from . import views

app_name = "projects"

urlpatterns = [
    path("", views.project_view, name="list"),
    path("create/", views.create_project, name="create"),
    path("<int:project_id>/delete/", views.delete_project, name="delete"),
    path("<int:project_id>/edit/", views.edit_project, name="edit"),
    path("<int:project_id>/detail/", views.project_detail, name="detail"),
    path("<int:project_id>/add_task/", views.add_task, name="add_task"),
    path("projects/<int:project_id>/toggle_task/<int:task_id>/", views.toggle_task, name="toggle_task"),
]

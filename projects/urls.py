from django.urls import path
from . import views

app_name = "projects"

urlpatterns = [
    path("", views.project_view, name="list"),
    path("create/", views.create_project, name="create"),
    path("<int:project_id>/delete/", views.delete_project, name="delete"),
    path("<int:project_id>/edit/", views.edit_project, name="edit"),
]

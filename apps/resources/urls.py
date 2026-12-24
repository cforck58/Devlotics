from django.urls import path
from . import views

urlpatterns = [
    path("", views.resource_list, name="resource_list"),
    path("manage/login/", views.resource_login, name="resource_login"),
    path("manage/logout/", views.resource_logout, name="resource_logout"),
    path("manage/", views.resource_dashboard, name="resource_dashboard"),
    path("manage/add/", views.resource_edit, name="resource_add"),
    path("manage/<int:pk>/edit/", views.resource_edit, name="resource_edit"),
    path("manage/<int:pk>/delete/", views.resource_delete, name="resource_delete"),
]

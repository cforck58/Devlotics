from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("resources/", include("apps.resources.urls")),
    path("", include("apps.core.urls")),
]

from django.contrib import admin
from django.urls import include, path
from django.contrib.sitemaps.views import sitemap
from apps.core.sitemaps import PublicSitemap
from apps.core.views import robots
from apps.resources import views as resource_views

urlpatterns = [
    path("sitemap.xml", sitemap, {"sitemaps": {"public": PublicSitemap}}, name="sitemap"),
    path("robots.txt", robots, name="robots"),
    path("ck/", resource_views.resource_dashboard, name="ck_dashboard"),
    path("ck/login/", resource_views.resource_login, name="ck_login"),
    path("ck/logout/", resource_views.resource_logout, name="ck_logout"),
    path("ck/add/", resource_views.resource_edit, name="ck_add"),
    path("ck/<int:pk>/edit/", resource_views.resource_edit, name="ck_edit"),
    path("ck/<int:pk>/delete/", resource_views.resource_delete, name="ck_delete"),
    path("admin/", admin.site.urls),
    path("resources/", include("apps.resources.urls")),
    path("", include("apps.core.urls")),
]

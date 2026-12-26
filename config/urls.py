from django.contrib import admin
from django.urls import include, path
from django.contrib.sitemaps.views import sitemap
from apps.core.sitemaps import PublicSitemap
from apps.core.views import robots

urlpatterns = [
    path("sitemap.xml", sitemap, {"sitemaps": {"public": PublicSitemap}}, name="sitemap"),
    path("robots.txt", robots, name="robots"),
    path("admin/", admin.site.urls),
    path("resources/", include("apps.resources.urls")),
    path("", include("apps.core.urls")),
]

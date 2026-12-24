from django.contrib import admin
from .models import Resource


@admin.register(Resource)
class ResourceAdmin(admin.ModelAdmin):
    list_display = ("title", "file_kind", "is_published", "created_at")
    list_filter = ("is_published", "created_at")
    search_fields = ("title", "description")
    list_editable = ("is_published",)
    readonly_fields = ("created_at",)

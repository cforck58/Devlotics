from pathlib import Path

from django.core.exceptions import ValidationError
from django.db import models


ALLOWED_EXTENSIONS = {".pdf", ".doc", ".docx"}
MAX_FILE_SIZE = 25 * 1024 * 1024


def validate_resource_file(upload):
    suffix = Path(upload.name).suffix.lower()
    if suffix not in ALLOWED_EXTENSIONS:
        raise ValidationError("Upload a PDF, DOC, or DOCX file.")
    if upload.size > MAX_FILE_SIZE:
        raise ValidationError("Files must be 25 MB or smaller.")


class Resource(models.Model):
    title = models.CharField(max_length=180)
    description = models.TextField(blank=True)
    file = models.FileField(upload_to="resources/%Y/%m/", validators=[validate_resource_file])
    is_published = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at", "title"]

    def __str__(self):
        return self.title

    @property
    def file_kind(self):
        return Path(self.file.name).suffix.removeprefix(".").upper()

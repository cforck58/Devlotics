from django import forms
from .models import Resource


class ResourceForm(forms.ModelForm):
    class Meta:
        model = Resource
        fields = ("title", "description", "file", "is_published")
        widgets = {
            "title": forms.TextInput(attrs={"placeholder": "e.g. Community Development Report"}),
            "description": forms.Textarea(attrs={"rows": 4, "placeholder": "A short description for visitors (optional)"}),
        }

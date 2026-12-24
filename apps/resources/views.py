from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from .forms import ResourceForm
from .models import Resource


def resource_list(request):
    resources = Resource.objects.filter(is_published=True)
    return render(request, "resources/list.html", {"resources": resources})


def resource_login(request):
    if request.user.is_authenticated and request.user.is_staff:
        return redirect("resource_dashboard")
    form = AuthenticationForm(request, data=request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.get_user()
        if user.is_staff:
            login(request, user)
            return redirect("resource_dashboard")
        form.add_error(None, "This account does not have access to resource management.")
    return render(request, "resources/login.html", {"form": form})


@require_POST
def resource_logout(request):
    logout(request)
    return redirect("resource_login")


@staff_member_required(login_url="resource_login")
def resource_dashboard(request):
    resources = Resource.objects.all()
    return render(request, "resources/dashboard.html", {"resources": resources})


@staff_member_required(login_url="resource_login")
def resource_edit(request, pk=None):
    resource = get_object_or_404(Resource, pk=pk) if pk else None
    form = ResourceForm(request.POST or None, request.FILES or None, instance=resource)
    if request.method == "POST" and form.is_valid():
        old_file_name = resource.file.name if resource and resource.file else None
        saved = form.save()
        if old_file_name and old_file_name != saved.file.name:
            saved.file.storage.delete(old_file_name)
        messages.success(request, f'“{saved.title}” was saved.')
        return redirect("resource_dashboard")
    return render(request, "resources/edit.html", {"form": form, "resource": resource})


@staff_member_required(login_url="resource_login")
@require_POST
def resource_delete(request, pk):
    resource = get_object_or_404(Resource, pk=pk)
    title = resource.title
    resource.file.delete(save=False)
    resource.delete()
    messages.success(request, f'“{title}” was deleted.')
    return redirect("resource_dashboard")

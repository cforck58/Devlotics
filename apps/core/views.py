from django.shortcuts import render
from django.http import HttpResponse


def home(request):
    return render(request, "home.html")


def robots(request):
    return HttpResponse(
        "User-agent: *\nAllow: /\nDisallow: /admin/\nDisallow: /resources/manage/\nDisallow: /ck/\n"
        "Sitemap: https://www.devlotics.com/sitemap.xml\n",
        content_type="text/plain; charset=utf-8",
    )

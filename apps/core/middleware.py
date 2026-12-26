from django.conf import settings
from django.http import HttpResponse


class CanonicalDomainMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        host = request.get_host().split(":", 1)[0].lower()
        if host in {"devlotics.com", settings.CANONICAL_DOMAIN}:
            if host != settings.CANONICAL_DOMAIN or not request.is_secure():
                response = HttpResponse(status=308)
                response["Location"] = f"https://{settings.CANONICAL_DOMAIN}{request.get_full_path()}"
                return response
        response = self.get_response(request)
        if host in settings.ALLOWED_HOSTS and request.path.startswith(("/admin/", "/resources/manage/")):
            response["X-Robots-Tag"] = "noindex, nofollow"
        return response

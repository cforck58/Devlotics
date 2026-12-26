from django.conf import settings
from django.contrib.sitemaps import Sitemap
from django.urls import reverse


class PublicSitemap(Sitemap):
    protocol = "https"

    def items(self):
        return ("home", "resource_list")

    def location(self, item):
        return reverse(item)

    def get_domain(self, site=None):
        return settings.CANONICAL_DOMAIN

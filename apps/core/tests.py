import json
from html.parser import HTMLParser
from urllib.parse import urlsplit
from xml.etree import ElementTree

from django.test import TestCase, override_settings
from django.urls import resolve


class PageMetadata(HTMLParser):
    def __init__(self):
        super().__init__()
        self.meta = {}
        self.canonicals = []
        self.ids = set()
        self.links = []
        self.structured_data = []
        self.in_json = False
        self.in_title = False
        self.titles = []
        self.images = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.add(attrs["id"])
        if tag == "meta":
            key = attrs.get("name") or attrs.get("property")
            if key:
                self.meta.setdefault(key, []).append(attrs.get("content"))
        if tag == "link" and attrs.get("rel") == "canonical":
            self.canonicals.append(attrs.get("href"))
        if tag == "a" and "href" in attrs:
            self.links.append(attrs["href"])
        if tag == "title":
            self.in_title = True
        if tag == "img":
            self.images.append(attrs.get("alt"))
        if tag == "script" and attrs.get("type") == "application/ld+json":
            self.in_json = True

    def handle_data(self, data):
        if self.in_json:
            self.structured_data.append(json.loads(data))
        if self.in_title:
            self.titles.append(data)

    def handle_endtag(self, tag):
        if tag == "script":
            self.in_json = False
        if tag == "title":
            self.in_title = False


@override_settings(ALLOWED_HOSTS=["testserver", "www.devlotics.com", "devlotics.com"])
class SeoTests(TestCase):
    def test_sitemap_and_pages(self):
        response = self.client.get("/sitemap.xml")
        self.assertEqual(response.status_code, 200)
        root = ElementTree.fromstring(response.content)
        urls = [node.text for node in root.findall("{*}url/{*}loc")]
        self.assertCountEqual(urls, [
            "https://www.devlotics.com/",
            "https://www.devlotics.com/resources/",
        ])
        titles = set()
        for url in urls:
            parsed = urlsplit(url)
            self.assertEqual((parsed.scheme, parsed.netloc), ("https", "www.devlotics.com"))
            page = self.client.get(parsed.path, secure=True, HTTP_HOST=parsed.netloc)
            self.assertEqual(page.status_code, 200)
            metadata = PageMetadata()
            metadata.feed(page.content.decode())
            self.assertEqual(metadata.canonicals, [url])
            self.assertEqual(len(metadata.titles), 1)
            self.assertTrue(metadata.titles[0].strip())
            titles.add(metadata.titles[0])
            self.assertTrue(all(metadata.images))
            for key in ("description", "robots", "og:title", "og:description", "og:url", "twitter:card"):
                self.assertEqual(len(metadata.meta[key]), 1)
            self.assertEqual(metadata.meta["robots"], ["index, follow"])
            self.assertTrue(metadata.structured_data)
            for link in metadata.links:
                if link.startswith("#"):
                    self.assertIn(link[1:], metadata.ids)
                elif link.startswith("/"):
                    resolve(link)
        self.assertEqual(len(titles), len(urls))

    def test_robots_and_redirects(self):
        response = self.client.get("/robots.txt")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Sitemap: https://www.devlotics.com/sitemap.xml")
        for host, secure in (("devlotics.com", True), ("www.devlotics.com", False)):
            response = self.client.get("/resources/?page=1", HTTP_HOST=host, secure=secure)
            self.assertEqual(response.status_code, 308)
            self.assertEqual(response["Location"], "https://www.devlotics.com/resources/?page=1")

    def test_management_is_not_indexable(self):
        response = self.client.get("/resources/manage/login/")
        self.assertEqual(response.status_code, 200)
        self.assertIn("noindex", response["X-Robots-Tag"])

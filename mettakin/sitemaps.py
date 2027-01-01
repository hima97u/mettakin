from django.contrib.auth.models import AnonymousUser
from django.contrib.sitemaps import Sitemap
from django.urls import reverse

from experiences.models import Experience, Phenomenon, Practice


class StorySitemap(Sitemap):
    def items(self):
        return Experience.objects.visible_to(AnonymousUser())

    def lastmod(self, story):
        return story.created_at


class PageSitemap(Sitemap):
    def items(self):
        return ["home", "ideas", "write"]

    def location(self, page):
        return reverse(page)


class PracticeSitemap(Sitemap):
    def items(self):
        return Practice.seen_in(Experience.objects.visible_to(AnonymousUser()))


class PhenomenonSitemap(Sitemap):
    def items(self):
        return Phenomenon.seen_in(Experience.objects.visible_to(AnonymousUser()))


sitemaps = {
    "stories": StorySitemap,
    "pages": PageSitemap,
    "practices": PracticeSitemap,
    "phenomena": PhenomenonSitemap,
}

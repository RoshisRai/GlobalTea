from django.contrib.sitemaps import Sitemap
from django.shortcuts import reverse

class StaticSitemap(Sitemap):
    priority = 1.0
    changefreq = 'daily'

    def items(self):
        return ['home', 'about', 'our-purpose', 'contact']

    def location(self, item):
        return reverse(item)
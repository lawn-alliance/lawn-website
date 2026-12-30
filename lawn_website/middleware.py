# middleware.py
# Django
from django.conf import settings


class FrontpageHostMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        host = request.get_host().split(":")[0].lower()
        if host in settings.FRONTPAGE_HOSTS:
            request.urlconf = "lawn_website.public_urls"
        return self.get_response(request)

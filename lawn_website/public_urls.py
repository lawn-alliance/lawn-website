# aa_frontpage/public_urls.py
# Django
from django.apps import apps
from django.conf import settings
from django.urls import include, path

from . import public_views

urlpatterns = [
    path("", public_views.public_home, name="public_home"),
    path("find-a-corp/", public_views.find_corp, name="find_corp"),
    path("bring-your-corp/", public_views.bring_corp, name="bring_corp"),
]

if settings.DEBUG and apps.is_installed("debug_toolbar"):
    urlpatterns += [path("__debug__/", include("debug_toolbar.urls"))]

"""App configuration"""

# Django
from django.apps import AppConfig
from django.utils.text import format_lazy

# Lawn Website Plugin
from lawn_website import __title_translated__, __version__


class ExampleConfig(AppConfig):
    """App config"""

    name = "lawn_website"
    label = "lawn_website"
    verbose_name = format_lazy(
        "{app_title} v{version}", app_title=__title_translated__, version=__version__
    )

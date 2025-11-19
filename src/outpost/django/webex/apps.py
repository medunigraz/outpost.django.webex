from django.apps import AppConfig
from django.utils.translation import gettext_lazy as _


class WebExConfig(AppConfig):
    name = __package__
    verbose_name = _("WebEx")

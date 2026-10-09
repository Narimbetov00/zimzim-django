"""Django AppConfig for ZimZim integration."""

from django.apps import AppConfig


class ZimZimConfig(AppConfig):
    """Django application configuration for zimzim_django."""

    name = "zimzim_django"
    verbose_name = "ZimZim Integration"
    default_auto_field = "django.db.models.BigAutoField"

    def ready(self) -> None:
        """Perform startup checks or initialization when Django loads the app."""
        pass

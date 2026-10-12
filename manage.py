#!/usr/bin/env python
"""Minimal manage.py for local testing and running commands with zimzim_django."""

import os
import sys

if __name__ == "__main__":
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "settings")

    try:
        from django.conf import settings
        from django.core.management import execute_from_command_line

        if not settings.configured:
            settings.configure(
                SECRET_KEY="zimzim-django-testing-secret-key",
                DEBUG=True,
                INSTALLED_APPS=[
                    "django.contrib.contenttypes",
                    "django.contrib.auth",
                    "zimzim_django",
                ],
                DATABASES={
                    "default": {
                        "ENGINE": "django.db.backends.sqlite3",
                        "NAME": ":memory:",
                    }
                },
                ZIMZIM={
                    "BASE_URL": os.getenv("ZIMZIM_BASE_URL", "https://api-kafe.zim-zim.uz"),
                    "PHONE": os.getenv("ZIMZIM_PHONE", "998901234567"),
                    "PASSWORD": os.getenv("ZIMZIM_PASSWORD", "your_password_here"),
                    "TIMEOUT": 30,
                },
            )
        execute_from_command_line(sys.argv)
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and available on your PYTHONPATH?"
        ) from exc

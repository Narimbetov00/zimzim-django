"""Management command to test ZimZim API connectivity and authentication."""

from __future__ import annotations

import time
from typing import Any

from django.core.management.base import BaseCommand

from zimzim_django.client import ZimZimClient
from zimzim_django.exceptions import ZimZimError


class Command(BaseCommand):
    help = "Test ZimZim API connectivity and credentials."

    def add_arguments(self, parser: Any) -> None:
        parser.add_argument(
            "--phone",
            type=str,
            help="Override phone number for test",
        )
        parser.add_argument(
            "--password",
            type=str,
            help="Override password for test",
        )
        parser.add_argument(
            "--base-url",
            type=str,
            help="Override base URL for test",
        )

    def handle(self, *args: Any, **options: Any) -> None:
        self.stdout.write(self.style.NOTICE("Testing connection to ZimZim API..."))

        phone = options.get("phone")
        password = options.get("password")
        base_url = options.get("base_url")

        client = ZimZimClient(
            base_url=base_url,
            phone=phone,
            password=password,
        )

        try:
            start_time = time.time()
            token = client.authenticate()
            elapsed_ms = (time.time() - start_time) * 1000

            masked_token = f"{token[:8]}...{token[-6:]}" if len(token) > 14 else "***"
            self.stdout.write(
                self.style.SUCCESS(
                    f"✓ ZimZim API authentication successful in {elapsed_ms:.2f}ms!\n"
                    f"  Token: {masked_token}"
                )
            )

            # Test fetching users
            self.stdout.write(self.style.NOTICE("Testing user list retrieval..."))
            users = client.users.get_users(per_page=5)
            self.stdout.write(
                self.style.SUCCESS(
                    f"✓ Successfully retrieved users! Count: {len(users.data)}"
                )
            )

        except ZimZimError as exc:
            self.stdout.write(
                self.style.ERROR(f"✗ ZimZim API Error: {exc.message}")
            )
        except Exception as exc:
            self.stdout.write(
                self.style.ERROR(f"✗ Unexpected Error: {exc}")
            )
        finally:
            client.close()

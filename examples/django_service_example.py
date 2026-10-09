"""Django service integration pattern example.

Demonstrates how to use ZimZimClient cleanly inside Django views, Celery tasks,
or service layers (e.g. in your app/services.py).
"""

from datetime import datetime
from typing import Any, Dict, List

from zimzim_django import ZimZimClient


class ZimZimSyncService:
    """Service class for syncing ZimZim data with local Django database models."""

    def __init__(self) -> None:
        # Initialized automatically using settings.ZIMZIM
        self.client = ZimZimClient()

    def sync_staff_users(self) -> int:
        """Fetch users from ZimZim and update or create them locally."""
        users_resp = self.client.users.get_users(per_page=100)
        synced_count = 0

        for user_data in users_resp.data:
            # Example Django Model sync:
            # StaffMember.objects.update_or_create(
            #     zimzim_id=user_data.id,
            #     defaults={
            #         "name": user_data.name,
            #         "phone": user_data.phone,
            #         "role": user_data.role.role if user_data.role else "",
            #     }
            # )
            synced_count += 1

        return synced_count

    def fetch_daily_report(self, target_date: datetime) -> Dict[str, Any]:
        """Fetch courier and waiter reports for a specific day."""
        start_of_day = target_date.replace(hour=0, minute=0, second=0, microsecond=0)
        end_of_day = target_date.replace(hour=23, minute=59, second=59, microsecond=999999)

        courier_data = self.client.reports.get_courier_report(
            start_at=start_of_day,
            end_at=end_of_day,
        )
        waiter_data = self.client.reports.get_waiter_report(
            start_at=start_of_day,
            end_at=end_of_day,
        )

        return {
            "date": target_date.strftime("%Y-%m-%d"),
            "couriers": courier_data.model_dump(),
            "waiters": waiter_data.model_dump(),
        }

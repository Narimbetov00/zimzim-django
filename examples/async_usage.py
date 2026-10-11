"""Asynchronous usage of AsyncZimZimClient."""

import asyncio
import os
from datetime import datetime, timedelta

from zimzim_django import AsyncZimZimClient, ZimZimError


async def main() -> None:
    base_url = os.getenv("ZIMZIM_BASE_URL", "https://api.zimzim.uz")
    phone = os.getenv("ZIMZIM_PHONE", "998901234567")
    password = os.getenv("ZIMZIM_PASSWORD", "your_password_here")

    print(f"Connecting asynchronously to ZimZim API ({base_url})...")

    async with AsyncZimZimClient(
        base_url=base_url,
        phone=phone,
        password=password,
    ) as client:
        try:
            # Parallel execution of multiple endpoints
            now = datetime.now()
            yesterday = now - timedelta(days=1)

            print("Fetching users, courier report, and waiter report in parallel...")
            users_task = client.users.get_users(per_page=5)
            courier_task = client.reports.get_courier_report(start_at=yesterday, end_at=now)
            waiter_task = client.reports.get_waiter_report(start_at=yesterday, end_at=now)

            users, courier_rep, waiter_rep = await asyncio.gather(
                users_task,
                courier_task,
                waiter_task,
            )

            print(f"✓ Users fetched: {len(users.data)}")
            print(f"✓ Courier report items: {len(courier_rep.data)}")
            print(f"✓ Waiter report items: {len(waiter_rep.data)}")

        except ZimZimError as err:
            print(f"ZimZim Error: {err.message}")


if __name__ == "__main__":
    asyncio.run(main())

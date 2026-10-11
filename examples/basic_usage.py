"""Basic synchronous usage of ZimZimClient."""

import os
from datetime import datetime, timedelta

from zimzim_django import ZimZimClient, ZimZimError


def main() -> None:
    # 1. Initialize client (uses params or env variables ZIMZIM_BASE_URL, ZIMZIM_PHONE, ZIMZIM_PASSWORD)
    base_url = os.getenv("ZIMZIM_BASE_URL", "https://api.zimzim.uz")
    phone = os.getenv("ZIMZIM_PHONE", "998901234567")
    password = os.getenv("ZIMZIM_PASSWORD", "your_password_here")

    print(f"Connecting to ZimZim API ({base_url})...")
    client = ZimZimClient(
        base_url=base_url,
        phone=phone,
        password=password,
    )

    try:
        # 2. Authentication (automatic on first request, but can also be explicit)
        token = client.authenticate()
        print(f"✓ Authenticated! Token: {token[:8]}...{token[-4:]}")

        # 3. Retrieve Users
        print("\n--- Users ---")
        users_resp = client.users.get_users(per_page=10)
        print(f"Total retrieved users: {len(users_resp.data)}")
        for user in users_resp.data[:3]:
            role_name = user.role.role if user.role else "N/A"
            print(f" - [{user.id}] {user.name} ({user.phone}) - Role: {role_name}")

        # 4. Filter Cashiers
        print("\n--- Cashiers ---")
        cashiers = client.users.get_cashiers()
        print(f"Cashiers found: {len(cashiers.data)}")

        # 5. Courier Reports (last 24 hours)
        print("\n--- Courier Reports ---")
        end_time = datetime.now()
        start_time = end_time - timedelta(days=1)

        courier_report = client.reports.get_courier_report(
            start_at=start_time,
            end_at=end_time,
        )
        print(f"Courier report records: {len(courier_report.data)}")

        # 6. Waiter Reports (last 24 hours)
        print("\n--- Waiter Reports ---")
        waiter_report = client.reports.get_waiter_report(
            start_at=start_time,
            end_at=end_time,
        )
        print(f"Waiter report records: {len(waiter_report.data)}")

    except ZimZimError as err:
        print(f"ZimZim Error: {err.message}")
    finally:
        client.close()


if __name__ == "__main__":
    main()

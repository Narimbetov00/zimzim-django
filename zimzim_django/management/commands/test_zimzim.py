"""Management command to test ZimZim API connectivity, auth, dashboard, and statistics."""

from __future__ import annotations

import time
from datetime import datetime, timedelta
from typing import Any

from django.core.management.base import BaseCommand

from zimzim_django.client import ZimZimClient
from zimzim_django.exceptions import ZimZimError
from zimzim_django.schemas import (
    CategoryListResponse,
    OrdersOnTableReportResponse,
    OrdersReportResponse,
    PlaceListResponse,
    UserAllListResponse,
    ZReportResponse,
)


class Command(BaseCommand):
    help = "Test ZimZim API connectivity, authentication, users, dashboard, and statistics."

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
            help="Override base URL for test (default: https://api-kafe.zim-zim.uz)",
        )

    def handle(self, *args: Any, **options: Any) -> None:
        base_url = options.get("base_url") or "https://api-kafe.zim-zim.uz"
        phone = options.get("phone")
        password = options.get("password")

        self.stdout.write(self.style.MIGRATE_HEADING(f"Connecting to ZimZim API ({base_url})..."))

        client = ZimZimClient(
            base_url=base_url,
            phone=phone,
            password=password,
        )

        try:
            # 1. Auth test
            start_time = time.time()
            token = client.authenticate()
            elapsed_ms = (time.time() - start_time) * 1000

            masked_token = f"{token[:8]}...{token[-6:]}" if len(token) > 14 else "***"
            self.stdout.write(
                self.style.SUCCESS(
                    f"✓ 1. Authentication successful in {elapsed_ms:.1f}ms! Token: {masked_token}"
                )
            )

            # 2. Users test
            users = client.users.get_users(per_page=5)
            self.stdout.write(
                self.style.SUCCESS(
                    f"✓ 2. Users endpoint responded! Retrieved: {len(users.data)} user(s)"
                )
            )

            # 3. Dashboard sales-by-day test (last 7 days)
            now = datetime.now()
            start_7d = now - timedelta(days=7)
            sales_days = client.dashboard.get_sales_by_day(start_at=start_7d, end_at=now)
            self.stdout.write(
                self.style.SUCCESS(
                    f"✓ 3. Dashboard (Sales by day) responded! Days count: {len(sales_days.items)}"
                )
            )
            if sales_days.items:
                last_day = sales_days.items[-1]
                self.stdout.write(
                    f"     Oxirgi kun: {last_day.date} | Buyurtmalar: {last_day.count} | Summa: {last_day.sum} so'm"
                )

            # 4. Main statistics test
            start_1d = now - timedelta(days=1)
            main_stats = client.statistics.get_main_statistics(start_at=start_1d, end_at=now)
            self.stdout.write(
                self.style.SUCCESS(
                    f"✓ 4. Main Statistics responded! Period: {main_stats.current.date if main_stats.current else 'N/A'}"
                )
            )
            if main_stats.current:
                self.stdout.write(
                    f"     Savdo (Sales): {main_stats.current.sales:,.0f} | Kassa: {main_stats.current.cashboxes:,.0f}"
                )

            # 5. Sales detail (payment methods: NAK, UZUM, YANDEX, UZCARD, HUMO, CLICK)
            sales_detail = client.statistics.get_sales_detail(start_at=start_1d, end_at=now)
            self.stdout.write(
                self.style.SUCCESS(
                    f"✓ 5. Payment details (salesDetail) responded!"
                )
            )
            self.stdout.write(
                f"     Naqd: {sales_detail.cash or 0} | Click: {sales_detail.click or 0} | "
                f"Payme/Uzum: {sales_detail.uzum or 0} | Uzcard: {sales_detail.uzcard or 0} | Humo: {sales_detail.humo or 0}"
            )

            # 6. Places test
            places = client.places.get_places()
            assert isinstance(places, PlaceListResponse)
            self.stdout.write(
                self.style.SUCCESS(
                    f"✓ 6. Places endpoint responded! Retrieved: {len(places.data)} place(s)"
                )
            )
            if places.data:
                sample_place = places.data[0]
                self.stdout.write(f"     Joy: {sample_place.name} (ID: {sample_place.id}, Tip: {sample_place.tip}%)")

            # 7. Categories test
            categories = client.categories.get_menu_categories()
            assert isinstance(categories, CategoryListResponse)
            self.stdout.write(
                self.style.SUCCESS(
                    f"✓ 7. Categories endpoint responded! Retrieved: {len(categories.data)} menu categories"
                )
            )
            if categories.data:
                sample_cat = categories.data[0]
                self.stdout.write(f"     Kategoriya: {sample_cat.name} (ID: {sample_cat.id})")

            # 8. All Users / Kitcheners and Cashiers test
            kitcheners = client.users.get_kitcheners()
            assert isinstance(kitcheners, UserAllListResponse)
            self.stdout.write(
                self.style.SUCCESS(
                    f"✓ 8a. User/All (Kitcheners) responded! Retrieved: {len(kitcheners.data)} kitchener(s)"
                )
            )
            if kitcheners.data:
                sample_chef = kitcheners.data[0]
                self.stdout.write(f"      Oshpaz: {sample_chef.name} (ID: {sample_chef.id}, Tel: {sample_chef.phone})")

            all_cashiers = client.users.get_all_cashiers()
            assert isinstance(all_cashiers, UserAllListResponse)
            self.stdout.write(
                self.style.SUCCESS(
                    f"✓ 8b. User/All (Cashiers) responded! Retrieved: {len(all_cashiers.data)} cashier(s)"
                )
            )
            if all_cashiers.data:
                sample_cashier = all_cashiers.data[0]
                self.stdout.write(f"      Kassir: {sample_cashier.name} (ID: {sample_cashier.id}, Tel: {sample_cashier.phone})")

            # 9. Z-Reports tests
            # Cashier Z-Report
            cashier_id = 42129
            z_cashier = client.reports.get_z_report_by_cashier(
                cashier_ids=cashier_id,
                start_at=start_1d,
                end_at=now,
            )
            assert isinstance(z_cashier, ZReportResponse)
            self.stdout.write(
                self.style.SUCCESS(
                    f"✓ 9a. Z-Report (by Cashier {cashier_id}) responded! HTML length: {len(z_cashier.html)} chars"
                )
            )

            # Place Z-Report
            if places.data:
                place_id = places.data[0].id
                z_place = client.reports.get_z_report_by_place(
                    place_ids=place_id,
                    start_at=start_1d,
                    end_at=now,
                )
                assert isinstance(z_place, ZReportResponse)
                self.stdout.write(
                    self.style.SUCCESS(
                        f"✓ 9b. Z-Report (by Place {place_id}) responded! HTML length: {len(z_place.html)} chars"
                    )
                )

            # Menu Z-Report
            if categories.data:
                cat_id = categories.data[0].id
                z_menu = client.reports.get_z_report_by_menu(
                    menu_ids=cat_id,
                    start_at=start_1d,
                    end_at=now,
                )
                assert isinstance(z_menu, ZReportResponse)
                self.stdout.write(
                    self.style.SUCCESS(
                        f"✓ 9c. Z-Report (by Menu {cat_id}) responded! HTML length: {len(z_menu.html)} chars"
                    )
                )

            # 10. Orders Report test
            orders_res = client.reports.get_orders_report(
                start_at=1791745200,
                end_at=1791831599,
                per_page=20,
            )
            assert isinstance(orders_res, OrdersReportResponse)
            self.stdout.write(
                self.style.SUCCESS(
                    f"✓ 10. Orders Report responded! Retrieved: {len(orders_res.data)} order(s), total: {orders_res.total}"
                )
            )
            if orders_res.data:
                first_order = orders_res.data[0]
                waiter_name = first_order.user.name if first_order.user else "N/A"
                table_str = f"Table {first_order.table.number}" if first_order.table else "No table"
                self.stdout.write(
                    f"      Buyurtma #{first_order.id} | Turi: {first_order.order_type_label} | Narx: {first_order.total_price_float:,.0f} so'm | Ofitsiant: {waiter_name} | {table_str}"
                )
                self.stdout.write(
                    f"      Mahsulotlar soni: {len(first_order.goods)}"
                )
                if first_order.goods and first_order.goods[0].dish:
                    sample_dish = first_order.goods[0].dish
                    self.stdout.write(
                        f"      1-taom: {sample_dish.name} (narxi: {sample_dish.price} so'm)"
                    )

            # 11. Orders on Table Report test
            table_orders_res = client.reports.get_orders_on_table_report(
                start_at=1791745200,
                end_at=1791831599,
                per_page=20,
            )
            assert isinstance(table_orders_res, OrdersOnTableReportResponse)
            self.stdout.write(
                self.style.SUCCESS(
                    f"✓ 11. Orders on Table Report responded! Retrieved: {len(table_orders_res.data)} table closure(s), total: {table_orders_res.total}"
                )
            )
            if table_orders_res.data:
                sample_t_order = table_orders_res.data[0]
                tx_info = ""
                if sample_t_order.transactions_on_table:
                    first_tx = sample_t_order.transactions_on_table[0]
                    tx_info = f" | To'lov: {first_tx.name} ({first_tx.numeric_sum:,.0f} so'm)"
                self.stdout.write(
                    f"      Joy: {sample_t_order.place} | Stol #{sample_t_order.number} | Summa: {sample_t_order.total_price_float:,.0f} so'm{tx_info}"
                )

            self.stdout.write(self.style.SUCCESS("\n🎉 Barcha ZimZim API endpointlari (shu jumladan Stollar bo'yicha hisobot, Buyurtmalar, Z-Report, Joylar, Kategoriyalar) 100% muvaffaqiyatli ishladi!"))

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


# ZimZim Django Integration

[![Python Version](https://img.shields.io/badge/python-3.9%2B-blue.svg)](https://www.python.org/)
[![Django Version](https://img.shields.io/badge/django-3.2%2B-green.svg)](https://www.djangoproject.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Professional, to'liq OOP tamoyillariga asoslangan, sinxron va asinxron imkoniyatlarga ega **ZimZim API** integratsiya kutubxonasi (Python SDK va Django ilovasi).

---

## 🌟 Asosiy xususiyatlari

- ⚡ **Sinxron va Asinxron:** `ZimZimClient` va `AsyncZimZimClient` orqali to'liq qo'llab-quvvatlash.
- 🔑 **Avtomatik Token Boshqaruvi:** Tokenni avtomatik olish, keshda saqlash (Django cache yoki in-memory) va muddati o'tganda yangilash (`auto-refresh on 401`).
- 👥 **Xodimlar boshqaruvi (Users):** Foydalanuvchilar ro'yxati, rollar bo'yicha qulay filtrlash (`cashier`, `courier`, `waiter`).
- 📊 **Hisobotlar (Reports):** Kuryerlar va ofitsiantlar bo'yicha umumiy va har bir xodim bo'yicha batafsil (`detail=1`) hisobotlar.
- 🛡️ **Tipizatsiya va Pydantic:** Pydantic v2 asosida qat'iy va xavfsiz ma'lumotlar modellari.
- ⚙️ **Django bilan uzviy integratsiya:** `settings.py` orqali bir xil markazlashgan konfiguratsiya.
- 🧪 **100% test qoplamasi:** `pytest` va `respx`/mock asosidagi ishonchli testlar.

---

## 📦 O'rnatish

Loyihangizga o'rnatish uchun:

```bash
pip install -e /path/to/zimzim-django
# yoki git orqali:
# pip install git+https://github.com/your-org/zimzim-django.git
```

---

## ⚙️ Django Sozlamalari (`settings.py`)

1. `INSTALLED_APPS` ro'yxatiga qo'shing:

```python
INSTALLED_APPS = [
    # ...
    "zimzim_django",
]
```

2. Konfiguratsiyani kiriting:

```python
ZIMZIM = {
    "BASE_URL": os.getenv("ZIMZIM_BASE_URL", "https://api.zimzim.uz"),
    "PHONE": os.getenv("ZIMZIM_PHONE", "998901234567"),
    "PASSWORD": os.getenv("ZIMZIM_PASSWORD", "your_password_here"),
    "TOKEN": os.getenv("ZIMZIM_TOKEN", ""),  # Agar statik token bo'lsa (ixtiyoriy)
    "TIMEOUT": 30.0,
    "MAX_RETRIES": 3,
    "CACHE_ENABLED": True,
    "CACHE_TIMEOUT": 43200,  # 12 soat
}
```

---

## 🚀 Foydalanish bo'yicha qo'llanma

### 1. Sinxron Foydalanish (`ZimZimClient`)

```python
from zimzim_django import ZimZimClient
from datetime import datetime, timedelta

# Mijozni yaratish (settings.py dagi ma'lumotlar avtomatik olinadi)
client = ZimZimClient()

# 1. Foydalanuvchilarni olish
users = client.users.get_users(per_page=20)
print(f"Topilgan xodimlar: {len(users.data)}")

# 2. Kassirlar ro'yxatini olish
cashiers = client.users.get_cashiers()

# 3. Kuryerlar hisoboti (so'nggi 24 soat)
end_date = datetime.now()
start_date = end_date - timedelta(days=1)

courier_report = client.reports.get_courier_report(
    start_at=start_date,
    end_at=end_date,
)

# 4. Muayyan ofitsiant bo'yicha batafsil hisobot (detail)
waiter_detail = client.reports.get_waiter_detail(
    user_id=42495,
    start_at=start_date,
    end_at=end_date,
)

client.close()
```

### 2. Asinxron Foydalanish (`AsyncZimZimClient`)

Yuqori yuklamali va parallel so'rovlar uchun:

```python
import asyncio
from datetime import datetime, timedelta
from zimzim_django import AsyncZimZimClient

async def run():
    now = datetime.now()
    yesterday = now - timedelta(days=1)

    async with AsyncZimZimClient() as client:
        # Bir vaqtning o'zida parallel yuklash
        users_task = client.users.get_users()
        couriers_task = client.reports.get_courier_report(start_at=yesterday, end_at=now)
        waiters_task = client.reports.get_waiter_report(start_at=yesterday, end_at=now)

        users, couriers, waiters = await asyncio.gather(
            users_task, couriers_task, waiters_task
        )
        print("Barcha ma'lumotlar yuklandi!")

asyncio.run(run())
```

---

## 🛠️ Mavjud API Servislari va Metodlari

### 🔑 `client.auth`
* `sign_in(phone, password)` — tizimga kirish va tokenni olish.
* `get_token()` — joriy faol tokenni olish.

### 👥 `client.users`
* `get_users(include=..., per_page=50, sort="id", role=None, raw=False)` — xodimlar ro'yxati.
* `get_all_users(role=None, user_type=1, page=1, per_page=15, sort=None)` — barcha foydalanuvchilar (`api/v1/app/user/all`).
* `get_kitcheners(...)` — oshpazlar (`role="kitchener"`).
* `get_cashiers(...)` — faqat kassirlar.
* `get_couriers(...)` — faqat kuryerlar.
* `get_waiters(...)` — faqat ofitsiantlar.
* `get_user_by_id(user_id)` — ID bo'yicha xodim ma'lumoti.

### 🍽️ `client.places`
* `get_places(page=1, per_page=15, sort=None)` — zallar, xonalar va stollar ro'yxati (`ТЕРАССА`, `БОЛЬШОЙ ЗАЛ`, `КАБИНА`, ...).
* `get_place_by_id(place_id)` — bitta joy ma'lumotlari.

### 📑 `client.categories`
* `get_categories(category_type=None, parent_id=None, sort="name", page=1, per_page=15)` — menyu va toifalar iyerarxiyasi.
* `get_menu_categories(...)` — asosiy taomlar menyusi toifalari (`type=5`).
* `get_category_by_id(category_id)` — bitta toifa ma'lumotlari.

### 🍲 `client.dishes`
* `get_dishes(page=1, per_page=15, sort="name", category_id=None, status=None, dish_type=None, search=None)` — taomlar katalogi ro'yxati (kategoriya, aktivlik, printer va oshpaz ma'lumotlari bilan).
* `get_dish(dish_id)` — ID bo'yicha bitta taomning to'liq ma'lumotlari (`api/v1/app/dishes/{id}`).
* `get_all_dishes(category_id=None, status=None, sort="name")` — menyudagi barcha sahifalardagi taomlarni avtomatik yig'ib bitta ro'yxatda qaytarish.

### 📦 `client.products`
* `get_products(page=1, per_page=15, sort="sort", product_type=None, status=None, storage_category_id=None, search=None, with_cost_price=True)` — mahsulotlar, yarim tayyor mahsulotlar (polufabrikatlar) va xom-ashyo katalogi (retseptura/tex-karta `recipes`, tannarx `costPrice`, o'lchov birligi `unit`, ombor toifasi `storageCategory` va ishlatilishi `uses` bilan).
* `get_product(product_id, with_cost_price=True)` — ID bo'yicha bitta mahsulot va uning to'liq retsepti/tex-kartasi (`api/v1/app/products/{id}`).
* `get_semi_finished_products(status=1)` — yarim tayyor mahsulotlar (Polufabrikat / П/Ф, `type=4`) ro'yxatini olish uchun qulay shortcut.
* `get_raw_materials(status=1)` — xom-ashyo va ingredientlar (`type=2`) ro'yxatini olish uchun qulay shortcut.
* `get_all_products(product_type=4)` — barcha sahifalardagi mahsulotlarni avtomatik sahifalab (auto-pagination) bitta ro'yxatda qaytarish.

### 🧾 `client.reports`
* `get_dishes_report(start_at, end_at, category=None, status=None)` — taomlar sotuv hisoboti (`items`, `total_sum`, `total_quantity`, `total_profit`, `by_category()`, `top_selling()`).
* `get_orders_report(start_at, end_at, include=..., per_page=20, page=1, sort="-id", status=None, order_type=None, user_id=None)` — buyurtmalar bo'yicha to'liq hisobot (`order_type`: 1=Dine-in, 2=Takeaway, 3=Delivery; `user_id`: ofitsiant filtri; `goods`, `table`, `dish`, `waiter`, `info`, `transactions` bilan).
* `get_orders_on_table_report(start_at, end_at, per_page=20, page=1, sort="-closed_date", table_id=None, place_id=None)` — stollar bo'yicha yopilgan buyurtmalar va to'lov turlari hisoboti (`transactions_on_table` bilan).
* `get_courier_report(start_at, end_at, raw=False)` — kuryerlar umumiy hisoboti.
* `get_courier_detail(user_id, start_at, end_at, raw=False)` — kuryer bo'yicha detallashgan hisobot.
* `get_waiter_report(start_at, end_at, raw=False)` — ofitsiantlar umumiy hisoboti.
* `get_waiter_detail(user_id, start_at, end_at, raw=False)` — ofitsiant bo'yicha detallashgan hisobot.
* `get_z_report(by, start_at, end_at, ...)` — universal Z-Hisobot (HTML chek shabloni).
* `get_z_report_by_cashier(cashier_ids, start_at, end_at)` — kassir bo'yicha Z-Hisobot.
* `get_z_report_by_waiter(waiter_ids, start_at, end_at, waiter_percent=1)` — ofitsiant bo'yicha Z-Hisobot.
* `get_z_report_by_kitchener(kitchener_ids, start_at, end_at)` — oshpaz/oshxona bo'yicha Z-Hisobot.
* `get_z_report_by_place(place_ids, start_at, end_at)` — zal/joy bo'yicha Z-Hisobot.
* `get_z_report_by_menu(menu_ids, start_at, end_at)` — menyu toifasi bo'yicha Z-Hisobot.

> **Eslatma:** `get_dishes_report` natijasi `DishesReportResponse` obyekti bo'lib, `report.total_sum`, `report.total_profit`, `report.top_selling(10)` va `report.by_category("shashlik")` kabi kuchli tahliliy imkoniyatlarga ega!

### 📈 `client.dashboard`
* `get_sales_by_day(start_at, end_at, raw=False)` — kunlar kesimida savdo dinamikasi (`doy`, `count`, `goods_count`, `sum`, `date`).

### 💰 `client.statistics`
* `get_main_statistics(start_at, end_at, raw=False)` — umumiy biznes statistikasi (`sales`, `cashboxes`, `operating_profit`, `orders`, `storage`, `percentage` o'sish).
* `get_sales_detail(start_at, end_at, raw=False)` — to'lov turlari bo'yicha tushumlar (`cash` / naqd, `click`, `uzum`, `yandex`, `uzcard`, `humo`).
* `get_detail_statistics(start_at, end_at, key="salesDetail")` — batafsil statistik ma'lumotlar.

> **Eslatma:** `start_at` va `end_at` parametrlariga bevosita `datetime`, `date` yoki Unix timestamp (`int`) berishingiz mumkin. Kutubxona ularni avtomatik tarzda kerakli formatga o'tkazadi.

---

## 🛑 Xatoliklarni boshqarish (Exceptions)

Barcha xatoliklar qat'iy iyerarxiyaga ega:

```python
from zimzim_django.exceptions import (
    ZimZimError,            # Asosiy exception
    ZimZimAuthError,        # 401 / Login-parol xatosi
    ZimZimNotFoundError,    # 404
    ZimZimValidationError,  # 422 / Ma'lumot formati xatosi
    ZimZimRateLimitError,   # 429
    ZimZimTimeoutError,     # Network timeout
    ZimZimConnectionError,  # Network aloqa xatosi
)

try:
    users = client.users.get_users()
except ZimZimAuthError as e:
    print("Avtorizatsiya muvaffaqiyatsiz bo'ldi:", e.message)
except ZimZimError as e:
    print("ZimZim umumiy xatoligi:", e.message)
```

---

## ⚡ Django Management Command

Ulanish va konfiguratsiyani tezkor tekshirish uchun:

```bash
python manage.py test_zimzim
```

Yoki boshqa foydalanuvchi bilan tekshirish:

```bash
python manage.py test_zimzim --phone 998901234567 --password your_password_here
```

---

## 🧪 Testlarni ishga tushirish

```bash
pytest -v
```

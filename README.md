<div align="left">

# <img src="https://api.iconify.design/lucide/ticket.svg?color=%23c84b31" width="28" height="28" alt="TicketFlash" valign="middle" />&nbsp; TicketFlash (`ticket_system`)

**Concert Ticketing Web Application built with Django** — Fullstack Web Application Lab 5 (Database Normalization, Django ORM, Class-Based Views, Function-Based Views, ModelForm Validation, PRG Pattern, and Editorial Minimalist UI).

<p>
  <img src="https://img.shields.io/badge/Python-3.12-18181b?style=flat-square&logo=python&logoColor=ffffff" alt="Python 3.12" />
  <img src="https://img.shields.io/badge/Django-6.1-092e20?style=flat-square&logo=django&logoColor=ffffff" alt="Django 6.1" />
  <img src="https://img.shields.io/badge/SQLite-Database-18181b?style=flat-square&logo=sqlite&logoColor=ffffff" alt="SQLite" />
  <img src="https://img.shields.io/badge/HTML5_%26_CSS3-Editorial_UI-18181b?style=flat-square&logo=css3&logoColor=ffffff" alt="HTML5 and CSS3" />
  <img src="https://img.shields.io/badge/Tests-6_Passing-1b6b46?style=flat-square&logo=pytest&logoColor=ffffff" alt="Tests Passing" />
</p>

</div>

---

## <img src="https://api.iconify.design/lucide/layers.svg?color=%23c84b31" width="20" height="20" alt="" valign="middle" />&nbsp; Core Capabilities

| Module | Implementation | Highlights |
| :--- | :--- | :--- |
| **Database & ORM** | `events/models.py`, `orders/models.py`, `payments/models.py` | Normalized `Category` (1:N with `Event`), `Order` (1:N with `Event`), and `Payment` (1:1 with `Order`). Uses `select_related()` to eliminate N+1 SQL queries. |
| **Class-Based Views** | `EventListView`, `EventDetailView` | Generic `ListView` and `DetailView` for clean concert listing and detail views with automatic Sold-Out state handling. |
| **Form & Business Logic** | `OrderForm`, `create_order`, `order_success` | Django `ModelForm` with custom `clean_quantity()` stock validation, `commit=False` assignment, real-time inventory deduction, CSRF protection, and Post/Redirect/Get (PRG) pattern. |
| **Templates & Static** | `base.html`, `static/css/style.css` | DRY template inheritance (`{% extends %}`, `{% block %}`), Django Template Language filters (`floatformat`, `default`, `striptags`), and custom Swiss Editorial CSS design system. |

---

## <img src="https://api.iconify.design/lucide/database.svg?color=%23c84b31" width="20" height="20" alt="" valign="middle" />&nbsp; Database Schema

```mermaid
erDiagram
    Category ||--o{ Event : "has (related_name='events')"
    Event ||--o{ Order : "receives (related_name='orders')"
    Order ||--o| Payment : "settled by (1:1)"

    Category {
        int id PK
        string name UK
    }

    Event {
        int id PK
        int category_id FK "SET_NULL"
        string title
        text description
        decimal price
        int available_tickets
    }

    Order {
        int id PK
        int event_id FK "CASCADE"
        string customer_email
        int quantity
        datetime created_at
    }

    Payment {
        int id PK
        int order_id FK "OneToOne CASCADE"
        decimal amount
        string status
        datetime paid_at
    }
```

---

## <img src="https://api.iconify.design/lucide/folder-tree.svg?color=%23c84b31" width="20" height="20" alt="" valign="middle" />&nbsp; Project Structure

```text
ticket_system-/
├── .gitignore
├── README.md
└── ticket_system/
    ├── config/
    │   ├── settings.py              # TEMPLATES['DIRS'], STATICFILES_DIRS, INSTALLED_APPS
    │   └── urls.py                  # Root URL routing (events, orders, payments)
    ├── events/
    │   ├── models.py                # Category & Event models
    │   ├── views.py                 # EventListView (select_related) & EventDetailView
    │   ├── urls.py
    │   └── templates/events/
    │       ├── event_list.html
    │       └── event_detail.html
    ├── orders/
    │   ├── models.py                # Order model
    │   ├── forms.py                 # OrderForm with clean_quantity() stock validation
    │   ├── views.py                 # create_order (FBV + PRG) & order_success
    │   ├── urls.py
    │   ├── tests.py                 # End-to-end automated Django test suite (6 tests)
    │   └── templates/orders/
    │       ├── order_form.html
    │       └── order_success.html
    ├── payments/
    │   ├── models.py                # Payment model (1:1 with Order)
    │   ├── views.py                 # checkout view
    │   ├── urls.py
    │   └── templates/payments/
    │       └── checkout.html
    ├── static/css/
    │   └── style.css                # Editorial minimal stylesheet
    ├── templates/
    │   └── base.html                # Master DTL layout
    ├── db.sqlite3
    └── manage.py
```

---

## <img src="https://api.iconify.design/lucide/route.svg?color=%23c84b31" width="20" height="20" alt="" valign="middle" />&nbsp; Application Routes

| Method | Path | URL Name | View Type | Purpose |
| :--- | :--- | :--- | :--- | :--- |
| `GET` | `/` | `event-home` | CBV (`ListView`) | List all concerts with categories via `select_related('category')` |
| `GET` | `/event/<int:pk>/` | `event-detail` | CBV (`DetailView`) | Display concert details, remaining stock, and booking CTA |
| `GET` / `POST` | `/orders/create/<int:event_id>/` | `order-create` | FBV | Render order form, validate stock, deduct tickets, redirect (PRG) |
| `GET` | `/orders/success/<int:order_id>/` | `order-success` | FBV | Display ticket confirmation receipt and calculated total price |
| `GET` | `/payments/checkout/` | `payment-checkout` | FBV | Payment checkout handoff screen |
| `GET` | `/admin/` | `admin:index` | Built-in | Django Admin interface for `Category`, `Event`, `Order`, `Payment` |

---

## <img src="https://api.iconify.design/lucide/terminal.svg?color=%23c84b31" width="20" height="20" alt="" valign="middle" />&nbsp; Quick Start

### 1. Clone and create virtual environment

```bash
git clone https://github.com/Chongdet/ticket_system-.git
cd ticket_system-
python3 -m venv venv
source venv/bin/activate
pip install django
```

### 2. Apply database migrations

```bash
cd ticket_system
python manage.py makemigrations
python manage.py migrate
```

### 3. Seed sample data (optional — pre-seeded in `db.sqlite3`)

```bash
python manage.py shell -c '
from events.models import Category, Event
cat_rock, _ = Category.objects.get_or_create(name="Rock Concert")
cat_pop, _ = Category.objects.get_or_create(name="T-Pop Festival")
Event.objects.get_or_create(
    title="Bodyslam Live in Arena",
    defaults=dict(category=cat_rock, description="คอนเสิร์ตใหญ่เต็มรูปแบบ", price=2500.00, available_tickets=50),
)
Event.objects.get_or_create(
    title="Ubon Music Fest 2026",
    defaults=dict(category=cat_pop, description="เทศกาลดนตรีฤดูหนาว", price=1200.00, available_tickets=5),
)
'
```

### 4. Start the development server

```bash
python manage.py runserver
```

Open `http://127.0.0.1:8000/` in your browser.

---

## <img src="https://api.iconify.design/lucide/shield-check.svg?color=%23c84b31" width="20" height="20" alt="" valign="middle" />&nbsp; Testing & Verification

Run the automated test suite from `ticket_system/`:

```bash
python manage.py test -v 2
```

Verified test cases in `orders/tests.py`:

- **Static Asset Resolution:** Confirms `static/css/style.css` is discovered by Django `staticfiles`.
- **N+1 Query Prevention:** Asserts `EventListView` executes in exactly `1` SQL query using `select_related('category')`.
- **Event Detail & Sold-Out Guard:** Verifies active booking CTA and automatic `Sold Out` state when `available_tickets == 0`.
- **Custom Form Validation:** Rejects `quantity <= 0` and quantities exceeding `event.available_tickets` without saving or deducting stock.
- **Stock Deduction & PRG Pattern:** Confirms valid order creation redirects via `302` to `order-success`, deducts inventory accurately, and computes `total_price`.
- **Checkout Handoff:** Verifies `/payments/checkout/` responds with `200 OK`.

---

## <img src="https://api.iconify.design/lucide/user.svg?color=%23c84b31" width="20" height="20" alt="" valign="middle" />&nbsp; Author

**Chongdet Jumpates** — Fullstack Web Application with Django (Lab 5)

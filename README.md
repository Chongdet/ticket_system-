<div align="left">

# <img src="https://api.iconify.design/lucide/ticket.svg?color=%23c84b31" width="28" height="28" alt="TicketFlash" valign="middle" />&nbsp; TicketFlash (`ticket_system`)

**เว็บแอปพลิเคชันระบบจองตั๋วคอนเสิร์ตด้วย Django** — ใบงานปฏิบัติการที่ 5 (Lab 5A & 5B) รายวิชา Fullstack Web Application ด้วย Django ครอบคลุมการออกแบบฐานข้อมูลตามหลัก Normalization, Django ORM (`select_related`), Class-Based Views (CBV), Function-Based Views (FBV), Django ModelForm พร้อม Custom Validation, กลไก PRG Pattern และส่วนติดต่อผู้ใช้สไตล์ Editorial Minimal

<p>
  <img src="https://img.shields.io/badge/Python-3.12-18181b?style=flat-square&logo=python&logoColor=ffffff" alt="Python 3.12" />
  <img src="https://img.shields.io/badge/Django-6.1-092e20?style=flat-square&logo=django&logoColor=ffffff" alt="Django 6.1" />
  <img src="https://img.shields.io/badge/SQLite-Database-18181b?style=flat-square&logo=sqlite&logoColor=ffffff" alt="SQLite" />
  <img src="https://img.shields.io/badge/HTML5_%26_CSS3-Editorial_UI-18181b?style=flat-square&logo=css3&logoColor=ffffff" alt="HTML5 และ CSS3" />
  <img src="https://img.shields.io/badge/Tests-6_ผ่านทั้งหมด-1b6b46?style=flat-square&logo=pytest&logoColor=ffffff" alt="Tests Passing" />
</p>

</div>

---

## <img src="https://api.iconify.design/lucide/user.svg?color=%23c84b31" width="20" height="20" alt="" valign="middle" />&nbsp; ข้อมูลผู้จัดทำ

| รายละเอียด | ข้อมูล |
| :--- | :--- |
| **ชื่อ - นามสกุล** | นาย ทรงเดช จำปาเทศ |
| **รหัสนักศึกษา** | `68114540214` |
| **รายวิชา** | Fullstack Web Application ด้วย Django (ใบงานปฏิบัติการที่ 5) |
| **Repository** | https://github.com/Chongdet/ticket_system- |

---

## <img src="https://api.iconify.design/lucide/layers.svg?color=%23c84b31" width="20" height="20" alt="" valign="middle" />&nbsp; ความสามารถหลักของระบบ

| ส่วนประกอบ | ไฟล์ที่เกี่ยวข้อง | รายละเอียดการทำงาน |
| :--- | :--- | :--- |
| **ฐานข้อมูล & ORM** | `events/models.py`, `orders/models.py`, `payments/models.py` | แยกตาราง `Category` เชื่อมกับ `Event` แบบ 1:N (`SET_NULL`), `Order` เชื่อมกับ `Event` แบบ 1:N และ `Payment` เชื่อมกับ `Order` แบบ 1:1 พร้อมใช้ `select_related()` เพื่อแก้ปัญหา N+1 Query |
| **Class-Based Views (CBV)** | `EventListView`, `EventDetailView` | ใช้ Generic `ListView` และ `DetailView` แสดงรายการและรายละเอียดคอนเสิร์ต พร้อมตรวจสอบสถานะบัตรหมด (`Sold Out`) อัตโนมัติ |
| **Form & Business Logic (FBV)** | `OrderForm`, `create_order`, `order_success` | ใช้ `ModelForm` ร่วมกับ Custom Validation (`clean_quantity()`) ตรวจสอบสต็อก, บันทึกด้วย `commit=False`, ตัดจำนวนตั๋วคงเหลือจริง, ป้องกัน CSRF และใช้ PRG Pattern (`redirect`) ป้องกันการสั่งซื้อซ้ำเมื่อกด Refresh |
| **Templates & Static Files** | `base.html`, `static/css/style.css` | สืบทอดแม่แบบด้วย DTL (`{% extends %}`, `{% block %}`) ตามหลัก DRY, ใช้ฟิลเตอร์ `floatformat`, `default`, `striptags` และออกแบบ UI สไตล์ Editorial Minimal |

---

## <img src="https://api.iconify.design/lucide/database.svg?color=%23c84b31" width="20" height="20" alt="" valign="middle" />&nbsp; โครงสร้างฐานข้อมูล (ER Diagram)

```mermaid
erDiagram
    Category ||--o{ Event : "จัดหมวดหมู่ (related_name='events')"
    Event ||--o{ Order : "มีคำสั่งซื้อ (related_name='orders')"
    Order ||--o| Payment : "ชำระเงิน (1:1)"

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

## <img src="https://api.iconify.design/lucide/folder-tree.svg?color=%23c84b31" width="20" height="20" alt="" valign="middle" />&nbsp; โครงสร้างโฟลเดอร์โปรเจกต์

```text
ticket_system-/
├── .gitignore
├── README.md
├── screenshots/
│   ├── Checkpoint1_Lab5A.png
│   └── Checkpoint2_Lab5B.png
└── ticket_system/
    ├── config/
    │   ├── settings.py              # ตั้งค่า TEMPLATES['DIRS'], STATICFILES_DIRS, INSTALLED_APPS
    │   └── urls.py                  # เส้นทาง URL หลัก (events, orders, payments)
    ├── events/
    │   ├── models.py                # โมเดล Category และ Event
    │   ├── views.py                 # EventListView (select_related) และ EventDetailView
    │   ├── urls.py
    │   └── templates/events/
    │       ├── event_list.html
    │       └── event_detail.html
    ├── orders/
    │   ├── models.py                # โมเดล Order
    │   ├── forms.py                 # OrderForm พร้อม clean_quantity() ตรวจสอบสต็อก
    │   ├── views.py                 # create_order (FBV + PRG) และ order_success
    │   ├── urls.py
    │   ├── tests.py                 # ชุดทดสอบอัตโนมัติ (6 เคส)
    │   └── templates/orders/
    │       ├── order_form.html
    │       └── order_success.html
    ├── payments/
    │   ├── models.py                # โมเดล Payment (1:1 กับ Order)
    │   ├── views.py                 # หน้า checkout
    │   ├── urls.py
    │   └── templates/payments/
    │       └── checkout.html
    ├── static/css/
    │   └── style.css                # ไฟล์ CSS หลักของระบบ
    ├── templates/
    │   └── base.html                # แม่แบบหน้าเว็บหลัก (Master Template)
    ├── db.sqlite3
    └── manage.py
```

---

## <img src="https://api.iconify.design/lucide/route.svg?color=%23c84b31" width="20" height="20" alt="" valign="middle" />&nbsp; เส้นทาง URL ของระบบ

| Method | URL Path | ชื่อ URL | ประเภท View | หน้าที่ |
| :--- | :--- | :--- | :--- | :--- |
| `GET` | `/` | `event-home` | CBV (`ListView`) | แสดงรายการคอนเสิร์ตทั้งหมดพร้อมหมวดหมู่ด้วย `select_related('category')` |
| `GET` | `/event/<int:pk>/` | `event-detail` | CBV (`DetailView`) | แสดงรายละเอียดคอนเสิร์ต ราคา และจำนวนบัตรคงเหลือ |
| `GET` / `POST` | `/orders/create/<int:event_id>/` | `order-create` | FBV | แสดงฟอร์มจองตั๋ว ตรวจสอบสต็อก บันทึกคำสั่งซื้อ ตัดสต็อก และ Redirect (PRG) |
| `GET` | `/orders/success/<int:order_id>/` | `order-success` | FBV | แสดงใบยืนยันคำสั่งซื้อและยอดชำระรวม |
| `GET` | `/payments/checkout/` | `payment-checkout` | FBV | หน้าชำระเงินของแอป Payments |
| `GET` | `/admin/` | `admin:index` | Built-in | ระบบจัดการหลังบ้าน Django Admin |

---

## <img src="https://api.iconify.design/lucide/monitor.svg?color=%23c84b31" width="20" height="20" alt="" valign="middle" />&nbsp; ตัวอย่างผลลัพธ์การทำงาน

### Checkpoint 1 (Lab 5A) — หน้าแสดงรายการ/รายละเอียดคอนเสิร์ต และโครงสร้างโฟลเดอร์
![Checkpoint 1 Lab 5A](screenshots/Checkpoint1_Lab5A.png)

### Checkpoint 2 (Lab 5B) — การทดสอบ Validation, หน้าสั่งซื้อสำเร็จ (PRG) และตัดสต็อกจริง
![Checkpoint 2 Lab 5B](screenshots/Checkpoint2_Lab5B.png)

---

## <img src="https://api.iconify.design/lucide/terminal.svg?color=%23c84b31" width="20" height="20" alt="" valign="middle" />&nbsp; วิธีการติดตั้งและรันโปรเจกต์

### 1. โคลนโปรเจกต์และสร้าง Virtual Environment

```bash
git clone https://github.com/Chongdet/ticket_system-.git
cd ticket_system-
python3 -m venv venv
source venv/bin/activate
pip install django
```

### 2. รัน Migration เพื่อสร้างตารางฐานข้อมูล

```bash
cd ticket_system
python manage.py makemigrations
python manage.py migrate
```

### 3. เพิ่มข้อมูลตัวอย่าง (หากต้องการรีเซ็ตข้อมูลเริ่มต้น)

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

### 4. เริ่มรันเซิร์ฟเวอร์พัฒนา

```bash
python manage.py runserver
```

เปิดเบราว์เซอร์ไปที่ `http://127.0.0.1:8000/`

---

## <img src="https://api.iconify.design/lucide/shield-check.svg?color=%23c84b31" width="20" height="20" alt="" valign="middle" />&nbsp; การทดสอบระบบ (Automated Tests)

รันชุดทดสอบทั้งหมดจากโฟลเดอร์ `ticket_system/`:

```bash
python manage.py test -v 2
```

รายการทดสอบที่ครอบคลุมใน `orders/tests.py`:

- **Static Files:** ยืนยันการโหลดไฟล์ `static/css/style.css` ผ่านระบบ `staticfiles`
- **Query Optimization (N+1 Prevention):** ตรวจสอบว่า `EventListView` ยิงคำสั่ง SQL เพียง `1` ครั้งด้วย `select_related('category')`
- **Event Detail & Sold-Out State:** ตรวจสอบปุ่มสั่งซื้อเมื่อยังมีบัตร และสถานะ `บัตรจำหน่ายหมดแล้ว (Sold Out)` เมื่อ `available_tickets == 0`
- **Custom Form Validation:** ตรวจสอบการปฏิเสธเมื่อกรอก `quantity <= 0` หรือกรอกเกินจำนวนบัตรคงเหลือโดยไม่บันทึกลงฐานข้อมูล
- **Stock Deduction & PRG Pattern:** ยืนยันการ Redirect `302` ไปหน้า `order-success`, การตัดสต็อกจริง และการคำนวณยอดชำระรวมถูกต้อง
- **Payments Checkout:** ยืนยันการเปิดหน้า `/payments/checkout/` ด้วยสถานะ `200 OK`

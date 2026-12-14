# 🎫 TicketFlash — ระบบจองตั๋วคอนเสิร์ตออนไลน์

โปรเจกต์ปฏิบัติการที่ 5 (Lab 5A & 5B) รายวิชา **Fullstack Web Application ด้วย Django** พัฒนาระบบแสดงรายการคอนเสิร์ต ตรวจสอบสต็อกตั๋วคงเหลือ และสั่งซื้อตั๋วออนไลน์ด้วย Django Framework

---

## ✨ ฟีเจอร์หลัก (Features)

* **Database Normalization & ORM Optimization:** แยกตารางหมวดหมู่ (`Category`) เชื่อมสัมพันธ์ 1-to-Many กับคอนเสิร์ต (`Event`) และใช้ `select_related()` เพื่อลดปัญหา $N+1$ Query
* **Template Inheritance & Static Files:** ใช้แม่แบบหลัก `base.html` ร่วมกับ Django Template Language (DTL) และตกแต่งหน้าเว็บด้วย CSS จากโฟลเดอร์ `static/`
* **Class-Based Views (CBV):** ใช้ `ListView` และ `DetailView` สำหรับแสดงรายการคอนเสิร์ตทั้งหมดและหน้ารายละเอียดคอนเสิร์ต
* **Form Processing & Business Logic (FBV):** ใช้ `ModelForm` ร่วมกับ Custom Validation (`clean_quantity`) ตรวจสอบจำนวนตั๋วคงเหลือก่อนสั่งซื้อ ตัดสต็อกจริงแบบอัตโนมัติ และป้องกันการกด Refresh สั่งซื้อซ้ำด้วยหลักการ **PRG Pattern (Post/Redirect/Get)**

---

## 🛠️ เทคโนโลยีที่ใช้ (Tech Stack)

* **Backend:** Python 3, Django 6.1.3
* **Frontend:** HTML5, CSS3, Django Template Language (DTL)
* **Database:** SQLite3

---

## 📂 โครงสร้างโปรเจกต์ (Project Structure)

```text
ticket_system/
├── config/                 # การตั้งค่าหลักของโปรเจกต์ (settings.py, urls.py)
├── events/                 # แอปจัดการหมวดหมู่และรายการคอนเสิร์ต (CBV)
├── orders/                 # แอปจัดการฟอร์มสั่งซื้อและตัดสต็อกตั๋ว (FBV + ModelForm)
├── payments/               # แอปจัดการการชำระเงิน
├── static/
│   └── css/
│       └── style.css       # ไฟล์ตกแต่ง UI หลักของระบบ
├── templates/
│   └── base.html           # แม่แบบ HTML หลัก (Template Inheritance)
├── manage.py
└── README.md
```

---

## 🚀 วิธีการติดตั้งและรันโปรเจกต์ (Installation & Run)

1. **เปิดใช้งาน Virtual Environment (Windows PowerShell):**
   ```powershell
   .\venv\Scripts\Activate.ps1
   ```

2. **อัปเดตโครงสร้างฐานข้อมูล (Migrations):**
   ```powershell
   python manage.py makemigrations
   python manage.py migrate
   ```

3. **รันเซิร์ฟเวอร์พัฒนา (Development Server):**
   ```powershell
   python manage.py runserver
   ```

4. เปิดเบราว์เซอร์ไปที่ `http://127.0.0.1:8000/`

---

## 👨‍💻 ผู้จัดทำ (Author)

* **ชื่อ-นามสกุล:** เขษมศักดิ์ แก่นทน
* **รหัสนักศึกษา:** 68114540090
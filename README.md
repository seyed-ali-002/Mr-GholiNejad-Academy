# 🎓 Mr GholiNejad Academy

<div align="center">

A comprehensive educational platform built with **Django**, providing course management, content publishing, user interaction, online payments, and an administrative dashboard.

**Python • Django • SQLite • HTML • CSS • JavaScript • Bootstrap**

---

### 🇮🇷 فارسی

**Mr GholiNejad Academy** یک سامانه آموزشی تحت وب است که با استفاده از **Django** توسعه یافته و امکاناتی مانند مدیریت محتوا، دسته‌بندی آموزش‌ها، تعامل کاربران، پرداخت آنلاین و پنل مدیریت را در قالب یک ساختار ماژولار ارائه می‌دهد.

</div>

---

# 🇬🇧 English

## Overview

Mr GholiNejad Academy is a modular web-based educational platform developed with Django. The project is designed to manage educational content, organize learning resources, handle user interactions, publish articles, process payments, and provide an administration interface for content management.

The application follows Django's **Model–View–Template (MVT)** architecture and separates business logic into independent applications, making the system easier to maintain and extend.

---

## Key Features

* Educational website with modular architecture
* Course and educational content management
* Blog and article publishing
* Content categorization
* User account management
* Notification system
* Online payment integration
* Administrative dashboard
* Landing page management
* Site configuration management
* Dynamic website content management
* Template-based server-side rendering

---

## Technology Stack

### Backend

* Python
* Django

### Frontend

* HTML5
* CSS3
* JavaScript
* Bootstrap
* Django Templates

### Database

* SQLite

### Version Control

* Git
* GitHub

---

## Project Architecture

The project follows Django's modular architecture, where each application is responsible for a dedicated business domain.

### Core Applications

### User

Responsible for:

* User accounts
* Authentication
* Profile management

### Post

Handles:

* Articles
* Educational content
* Content publishing

### Categories

Responsible for:

* Course categorization
* Content organization

### Payment

Provides:

* Payment workflow
* Transaction management

### Notification

Manages:

* User notifications
* System messages

### Talk

Supports:

* User communication
* Interaction features

### Site Setting

Responsible for:

* Dynamic website configuration
* Homepage content
* About page
* Menus
* General site information

### Admin Panel

Provides administrative tools for managing platform resources.

### Advertise Landing

Dedicated module for landing pages and promotional content.

---

## Project Structure

```text
Project/
│
├── user/
├── post/
├── categories/
├── payment/
├── notification/
├── talk/
├── site_setting/
├── admin_panel/
├── admin_requests/
├── advertise_landing/
├── templates/
│
└── Project/
```

---

## Software Engineering Highlights

This project demonstrates practical implementation of:

* Django MVT Architecture
* Modular Application Design
* Multi-App Project Organization
* Dynamic Content Management
* Educational Platform Development
* Authentication & User Management
* Payment Integration
* Content Categorization
* Server-Side Rendering
* Database Modeling
* Django ORM
* Administrative Dashboard Development

---

## Business Modules

The platform is organized into several functional modules:

* User Management
* Educational Content Management
* Article Publishing
* Category Management
* Payment Processing
* Notifications
* Site Configuration
* Landing Pages
* Administrative Operations

This modular separation improves maintainability and simplifies future feature development.

---

## Security

Current architecture benefits from Django's built-in security mechanisms, including:

* Authentication system
* Session management
* CSRF protection
* ORM-based database interaction
* Form validation

Potential improvements:

* Role-Based Access Control (RBAC)
* Two-Factor Authentication (2FA)
* Environment-based configuration
* Audit logging
* Rate limiting
* API authentication using JWT

---

## Scalability

The modular structure allows future expansion without significant architectural changes.

Possible enhancements include:

* PostgreSQL migration
* Django REST Framework
* Redis caching
* Docker containerization
* Asynchronous task processing (Celery)
* Object storage for media files
* CI/CD automation
* Cloud deployment

---

## Future Improvements

* RESTful API
* Mobile application support
* Advanced search
* Course enrollment workflow
* Instructor dashboard
* Analytics and reporting
* Email notification system
* Docker support
* Automated testing
* Continuous Integration

---

## Project Highlights

This project demonstrates experience with:

* Django backend development
* Educational platform architecture
* Modular software design
* Content Management Systems (CMS)
* Authentication and authorization
* Payment integration
* Dynamic website management
* Relational database design
* Django ORM
* Scalable project organization

---

# 🇮🇷 فارسی

## معرفی پروژه

**Mr GholiNejad Academy** یک سامانه آموزشی تحت وب است که با فریم‌ورک **Django** توسعه یافته و برای مدیریت محتوای آموزشی، انتشار مقالات، دسته‌بندی مطالب، مدیریت کاربران، پرداخت آنلاین و مدیریت بخش‌های مختلف وب‌سایت طراحی شده است.

ساختار پروژه به صورت **ماژولار** پیاده‌سازی شده و هر بخش از سامانه در قالب یک اپلیکیشن مستقل توسعه یافته است که توسعه و نگهداری پروژه را ساده‌تر می‌کند.

---

## امکانات اصلی

* مدیریت کاربران
* انتشار مقالات و محتوای آموزشی
* دسته‌بندی مطالب
* مدیریت صفحات سایت
* مدیریت اسلایدرها و محتوای صفحه اصلی
* سیستم اعلان‌ها
* پرداخت آنلاین
* پنل مدیریت
* مدیریت تنظیمات سایت
* مدیریت صفحات فرود (Landing Page)
* ساختار ماژولار مبتنی بر Django

---

## تکنولوژی‌های استفاده‌شده

### Backend

* Python
* Django

### Frontend

* HTML
* CSS
* JavaScript
* Bootstrap
* Django Templates

### Database

* SQLite

### ابزارها

* Git
* GitHub

---

## معماری پروژه

پروژه بر پایه معماری **Model–View–Template (MVT)** توسعه یافته و هر قابلیت در قالب یک اپلیکیشن مجزا پیاده‌سازی شده است.

### ماژول‌های اصلی

* مدیریت کاربران
* مدیریت مقالات
* دسته‌بندی محتوا
* مدیریت پرداخت
* سیستم اعلان‌ها
* مدیریت صفحات سایت
* پنل مدیریت
* صفحات تبلیغاتی و Landing Page
* تنظیمات پویا برای بخش‌های مختلف وب‌سایت

---

## ساختار پروژه

```text
Project/
│
├── user/
├── post/
├── categories/
├── payment/
├── notification/
├── talk/
├── site_setting/
├── admin_panel/
├── admin_requests/
├── advertise_landing/
├── templates/
```

---

## مفاهیم مهندسی نرم‌افزار

در این پروژه از مفاهیم زیر استفاده شده است:

* معماری MVT در Django
* طراحی ماژولار
* توسعه چند اپلیکیشنی
* مدیریت محتوای پویا
* طراحی پایگاه داده رابطه‌ای
* استفاده از Django ORM
* مدیریت کاربران
* احراز هویت
* مدیریت پرداخت
* توسعه پنل مدیریت
* Server-side Rendering

---

## امنیت

قابلیت‌های امنیتی موجود:

* سیستم احراز هویت Django
* مدیریت Session
* محافظت در برابر CSRF
* اعتبارسنجی فرم‌ها
* استفاده از ORM برای ارتباط با پایگاه داده

پیشنهادهای توسعه:

* مدیریت نقش‌ها (RBAC)
* احراز هویت دومرحله‌ای
* استفاده از JWT برای API
* ثبت رویدادها (Audit Log)
* محدودسازی درخواست‌ها (Rate Limiting)

---

## قابلیت توسعه

ساختار ماژولار پروژه امکان افزودن قابلیت‌های جدید را بدون تغییرات اساسی در معماری فراهم می‌کند.

قابلیت‌های پیشنهادی:

* توسعه REST API
* استفاده از PostgreSQL
* Docker
* Redis Cache
* Celery
* CI/CD
* تست خودکار
* استقرار ابری

---

## نکات برجسته پروژه

این پروژه نمونه‌ای از پیاده‌سازی یک سامانه آموزشی با استفاده از Django است و مفاهیم زیر را به نمایش می‌گذارد:

* توسعه Backend با Django
* طراحی معماری ماژولار
* توسعه سیستم مدیریت محتوا (CMS)
* طراحی پایگاه داده رابطه‌ای
* مدیریت کاربران
* سیستم پرداخت
* مدیریت محتوای پویا
* طراحی پنل مدیریت
* سازمان‌دهی پروژه‌های بزرگ Django
* توسعه نرم‌افزارهای تحت وب قابل توسعه

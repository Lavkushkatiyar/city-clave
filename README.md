# City-Clave

City-Clave is a full-stack web application built using **Django**, **Python**,
**Bootstrap**, and **SQLite**.\
The platform allows users to book services, manage accounts, and interact with
service providers through a simple and intuitive interface.

---

## Features

- User authentication (Login / Logout)
- Service booking system
- Provider functionality (service providers can be added via admin panel)
- Admin dashboard using Django Admin
- Responsive UI built with Bootstrap
- SQLite database for development

---

## Tech Stack

- **Backend:** Python, Django
- **Frontend:** HTML, CSS, Bootstrap
- **Database:** SQLite
- **Authentication:** Django Auth System

---

## Setup Instructions

### 1. Clone the repository

git clone <repo-url> cd city-clave

### 2. Create virtual environment

python -m venv venv source venv/bin/activate # Windows: venv\Scripts\activate

### 3. Install dependencies

pip install -r requirements.txt

### 4. Run migrations

python manage.py migrate

### 5. Start server

python manage.py runserver

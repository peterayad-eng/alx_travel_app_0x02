# 🏡 alx_travel_app_0x00

A Django-based backend for an Airbnb-style rental platform. This project is built as part of the **ALX Backend Specialization** and demonstrates modular architecture, database modeling, RESTful APIs, and testing.

## 📁 Project Structure

alx_travel_app_0x00/

├── alx_travel_app/

│ ├── alx_travel_app/

│ │ ├── init.py

│ │ ├── asgi.py

│ │ ├── settings.py

│ │ ├── urls.py

│ │ ├── wsgi.py

│ │ └── requirement.txt

│ ├── listings/

│ │ ├── init.py

│ │ ├── admin.py

│ │ ├── apps.py

│ │ ├── models.py

│ │ ├── views.py

│ │ ├── serializers.py

│ │ ├── urls.py

│ │ ├── tests.py

│ │ └── management/

│ └── manage.py


---

## 🚀 Features

- 🔐 **Custom User Model** with email and role fields
- 🏠 **Property Listings** including title, description, location, price, etc.
- 🧪 **Unit Tests** for major components
- 🌱 **Seeding Script** for sample data
- 🧩 **Modular App Structure** for scalability

---

## 📦 Requirements

- Python 3.10+
- Django 4.x
- pip / virtualenv

---

## 🛠️ Installation

1. **Clone the project:**

```bash
git clone https://github.com/your-username/alx_travel_app_0x00.git
cd alx_travel_app_0x00
```

2. Set up a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:

```bash
pip install -r alx_travel_app/requirement.txt
```

4. Apply migrations:

```bash
cd alx_travel_app
python manage.py migrate
```

5. Create a superuser (for admin access):

```bash
python manage.py createsuperuser
```

6. Seed data:

```bash
python manage.py seed_listings
```

7. Run the development server:

```bash
python manage.py runserver
```

---

## API Endpoints

### Listings
- `GET /api/listings/` - List all available properties
- `POST /api/listings/` - Create new property listing
- `GET /api/listings/{id}/` - Get specific listing
- `PUT /api/listings/{id}/` - Update listing
- `DELETE /api/listings/{id}/` - Remove listing

### Bookings
- `GET /api/bookings/` - List your bookings
- `POST /api/bookings/` - Create new booking

---


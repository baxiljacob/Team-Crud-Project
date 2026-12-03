# Team CRUD Project – Product Management System

A Django-based Product Management System developed as part of the Git & Django Practical Examination at SMEC Technologies.

## Project Overview

This project implements CRUD operations (Create, Read, Update, Delete) to manage product information.

### Product Details

- Product Name
- Category
- Price
- Quantity

## Technologies Used

- Python
- Django 6.1.4
- HTML5
- CSS3
- Bootstrap 5
- SQLite
- Git & GitHub

## Team Members

| Member | Name | Responsibility |
|---|---|---|
| 1 | Basil Jacob | Django Setup & Create |
| 2 | Afrin Fathima | Read Products |
| 3 | Thejus | Update Products |
| 4 | Jismiya | Delete Products |

## Project Structure

```text
Team Crud Project/
│
├── config/
├── products/
│   ├── migrations/
│   ├── templates/
│   │   └── products/
│   ├── admin.py
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
├── manage.py
├── db.sqlite3
└── requirements.txt
```

## CRUD Operations

1. Create – Add new products.
2. Read – Display all products.
3. Update – Edit existing products.
4. Delete – Remove products with confirmation.

## Installation and Setup

```bash
git clone https://github.com/baxiljacob/Team-Crud-Project.git

cd Team-Crud-Project

python -m venv venv

venv\Scripts\activate

pip install -r requirements.txt

python manage.py migrate

python manage.py runserver
```

Open http://127.0.0.1:8000/ in your browser.

## GitHub Repository

https://github.com/baxiljacob/Team-Crud-Project

## Academic Project

Developed by a team of four members for the Git & Django Practical Examination.

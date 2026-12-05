# StockMaster – Inventory & Order Management System

StockMaster is a web-based Inventory and Order Management System developed using Python, Django, and MySQL. It helps businesses manage products, suppliers, purchases, sales, and inventory efficiently.

## Features

- User Authentication and Role-Based Access Control
- Admin, Manager, and Staff Roles
- Product Management (CRUD)
- Supplier Management
- Inventory and Stock Management
- Purchase Management
- Automatic Stock Updates on Purchases
- Sales Management
- Automatic Stock Reduction on Sales
- Low Stock Alerts
- Dashboard with Statistics and Charts
- Purchase Invoice Details
- Sales Invoice Details

## Technology Stack

- **Backend:** Python, Django
- **Frontend:** HTML, CSS, Bootstrap 5
- **Database:** MySQL
- **Charts:** Chart.js
- **Version Control:** Git and GitHub

## Project Structure

```text
StockMaster/
│
├── accounts/
├── config/
├── dashboard/
├── inventory/
├── products/
├── purchases/
├── sales/
├── suppliers/
├── templates/
├── manage.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/ShivrajAherpatil/StockMaster.git
cd StockMaster
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root directory.

Add the following variables with your own local configuration:

```env
DJANGO_SECRET_KEY=your_django_secret_key
DEBUG=True

DB_NAME=stockmaster_db
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_HOST=127.0.0.1
DB_PORT=3306
```

**Note:** Never upload your `.env` file to GitHub.

### 5. Create MySQL Database

Create a database named:

```sql
CREATE DATABASE stockmaster_db;
```

### 6. Run Migrations

```bash
python manage.py migrate
```

### 7. Create Superuser

```bash
python manage.py createsuperuser
```

### 8. Start Development Server

```bash
python manage.py runserver
```

Open your browser:

http://127.0.0.1:8000/login/

## Developer

**Shivraj Aher**

M.Sc. Computer Science  
MIT ACSC, Alandi, Pune

GitHub: https://github.com/ShivrajAherpatil

---

Developed as a Python Django Full Stack Development Project.
# LoanWise – Loan Application System

## About the Project

LoanWise is a web-based Loan Application System developed using Python and Django. The application allows users to explore different loan options, calculate monthly EMI payments, check loan eligibility, and submit loan applications online.

The system also provides an admin interface where administrators can manage users, view loan applications, and manage application records.

## Features

### User Features
- User Registration and Login
- User Dashboard
- View Available Loan Types
- Loan EMI Calculator
- Loan Eligibility Checker
- Apply for Loans
- Submit Loan Application Details
- View Loan Application Information

### Admin Features
- Django Admin Dashboard
- Manage User Accounts
- Add and Manage Loan Types
- View Submitted Loan Applications
- Manage Loan Application Records
- Monitor Application Details

## Technologies Used

- **Frontend:** HTML, CSS, JavaScript
- **Backend:** Python, Django
- **Database:** SQLite
- **Admin Panel:** Django Administration

## Project Structure

```text
LoanWise/
│
├── manage.py
├── db.sqlite3
│
├── project_name/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── app_name/
│   ├── migrations/
│   ├── templates/
│   ├── static/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── forms.py
│   └── admin.py
│
└── README.md
```

*Note: Replace `project_name` and `app_name` with your actual Django folder and app names.*

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/LoanWise.git
```

### 2. Navigate to the Project Folder

```bash
cd LoanWise
```

### 3. Install Django

```bash
python -m pip install django
```

### 4. Apply Database Migrations

```bash
python manage.py makemigrations
```

```bash
python manage.py migrate
```

### 5. Create an Admin Account

```bash
python manage.py createsuperuser
```

### 6. Run the Development Server

```bash
python manage.py runserver
```

### 7. Open the Application

Visit the following URL in your browser:

http://127.0.0.1:8000/

To access the Django Admin Panel:

http://127.0.0.1:8000/admin/

## How the Application Works

1. Users register and log in to the application.
2. Users explore the available loan types.
3. Users calculate their monthly EMI based on loan amount, interest rate, and repayment period.
4. Users check their loan eligibility by providing the required details.
5. Eligible users can submit loan applications.
6. Administrators can access submitted applications through the admin dashboard and manage application records.

## EMI Calculation

The application uses the standard EMI formula:

**EMI = P × R × (1 + R)ⁿ / ((1 + R)ⁿ − 1)**

Where:

- P = Principal Loan Amount
- R = Monthly Interest Rate
- N = Loan Tenure in Months

## Future Enhancements

- Loan Application Status Tracking
- Email Notifications
- Document Upload Facility
- Loan Approval and Rejection Workflow
- Improved User Dashboard
- Enhanced Security and Validation

## Author

**Gayathri**

B.Tech – Computer Science and Engineering (2025)

## License

This project is developed for educational and learning purposes.
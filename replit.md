# Water Kiosk Payment System

## Overview
A Django-based Water Kiosk Payment System that enables users to purchase water using M-Pesa STK Push. The system calculates payment based on liters of water (KES 2 per liter) and initiates M-Pesa payment prompts on the user's phone.

## Project Structure
```
.
├── waterkiosk/              # Django project settings
│   ├── settings.py          # Configuration with Daraja API settings
│   ├── urls.py              # Root URL configuration
│   ├── middleware.py        # Cache control middleware
│   └── wsgi.py              # WSGI application
├── payments/                # Main application
│   ├── models.py            # WaterPayment model
│   ├── views.py             # Payment views and STK Push logic
│   ├── forms.py             # Payment form validation
│   ├── daraja.py            # M-Pesa Daraja API client
│   ├── admin.py             # Admin panel configuration
│   └── urls.py              # App URL patterns
├── templates/               # HTML templates
│   ├── base.html            # Base template
│   └── payments/
│       └── home.html        # Landing page with payment form
├── static/                  # Static assets
│   ├── css/style.css        # Custom styles
│   └── js/payment.js        # Payment form JavaScript
├── manage.py                # Django management script
└── requirements.txt         # Python dependencies
```

## Key Features
- Bootstrap 5 responsive landing page with hero section
- Phone number validation (254XXXXXXXXX format)
- Real-time amount calculation (KES 2 per liter)
- M-Pesa Daraja STK Push integration (sandbox mode)
- Transaction tracking with WaterPayment model
- Django admin panel for transaction management

## Environment Variables
- `DARAJA_KEY` - M-Pesa Consumer Key
- `DARAJA_SECRET` - M-Pesa Consumer Secret
- `DARAJA_SHORTCODE` - Business Shortcode (default: 174379 for sandbox)
- `DARAJA_PASSKEY` - Lipa Na M-Pesa Passkey
- `DARAJA_CALLBACK_URL` - Public URL for M-Pesa callback (e.g., https://your-domain.com/callback/)

Note: For production, ensure DARAJA_CALLBACK_URL points to your publicly accessible /callback/ endpoint so M-Pesa can send payment confirmations.

## Database
- SQLite database (db.sqlite3)
- WaterPayment model: phone, liters, amount, mpesa_ref, status, created

## How to Run
```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver 0.0.0.0:5000
```

## Admin Access
Create a superuser to access the admin panel:
```bash
python manage.py createsuperuser
```
Then visit `/admin/` to manage transactions.

## Recent Changes
- December 5, 2025: Initial project setup with full M-Pesa integration

# 🚗 Django Car Rental Website

A full-featured **Car Rental Management System** built with **Django**, allowing customers to book cars for specific dates and dealers to manage their listings. The platform supports **user authentication**, **payment checkout**, **booking management**, **review system**, and **calendar-based availability tracking**.

---

## 🧩 Features

### 👥 User Features
- Register and Login (Email, Google, or Phone OTP)
- Browse and Search Cars by category, type, or price
- View car details with ratings and reviews
- Select rental date range — booked dates show **red dots**
- Secure Checkout Page before payment
- Booking Confirmation + Success Page
- User Dashboard:
  - View Profile & KYC Verification
  - See total, completed & upcoming rentals
  - Manage Addresses

---

### 🧑‍💼 Dealer Features
- Add Car
- Manage Car Availability
- View all Bookings for their Cars
- Dashboard showing car stats (total cars, active, booked, etc.)

---

### ⚙️ Admin Features
- Manage Users, Dealers, and Bookings
- Approve or Reject Car Listings
- Generate Reports (Cars, Bookings, Dealers)
- Handle KYC Verification

---

## 💳 Booking Flow

1. User selects a car → chooses dates 
2. Proceeds to **Checkout Page**
3. Enters billing & payment details
4. Gets **Booking Success Page** with Invoice download option

---

## 🧠 Tech Stack

| Category | Technology |
|-----------|-------------|
| Backend | Django 5+, Python 3 |
| Frontend | HTML5, CSS3, JavaScript, Bootstrap 5 |
| Database | SQLite |
| Authentication | Django Auth |

---

## 📂 Project Structure

```
car_rental/
│
├── accounts/          # User and dealer authentication, dashboard
├── cars/              # Car listing, availability, reviews
├── bookings/          # Booking, checkout, invoice generation
├── templates/         # All HTML templates
├── static/            # CSS, JS, Images
├── manage.py
└── requirements.txt
```

---

## 🚀 Installation Guide

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/Ashutosh4136/car_rental.git
cd car_rental
```

### 2️⃣ Create Virtual Environment
```bash
python -m venv venv
venv\Scripts\activate    # Windows
source venv/bin/activate # Mac/Linux
```

### 3️⃣ Install Dependencies
```bash
pip install -r requirement.txt
```

### 4️⃣ Apply Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5️⃣ Create Superuser
```bash
python manage.py createsuperuser
```

### 6️⃣ Run Server
```bash
python manage.py runserver
```

Now open your browser and go to:
```
http://127.0.0.1:8000/
```




---

## 🧮 Future Enhancements
- Add Real-time Booking Notifications
- Integrate Google Maps for pickup locations
- Dynamic Pricing per hour/day/week
- Add Coupon & Referral System
- Vehicle Insurance & Damage Claims Tracking

---

## 👨‍💻 Author

**Ashutosh Rath**  
🚀 Backend Developer | Django & Cloud Enthusiast  
🔗 [LinkedIn](https://www.linkedin.com/in/ashutosh-rath14) | [GitHub](https://github.com/Ashutosh4136) | 

---

## 📝 License
This project is licensed under the **MIT License** – feel free to use and modify it.

---

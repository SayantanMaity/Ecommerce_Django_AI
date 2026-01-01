# 🛒 AI-Based E-commerce Website using Django

This is a full-stack E-commerce web application developed using **Python and Django**.
The project allows users to browse products, add items to a cart, log in securely,
place orders, and receive basic product recommendations.

**Submitted By:** Sayantan Maity

---

## 📌 Project Features
- Product listing with images
- Add to Cart & Remove from Cart
- Session-based shopping cart
- User login & logout (Django Authentication)
- Checkout & order confirmation
- Admin panel for product & category management
- Category-based product recommendation logic

---

## 🛠️ Technologies Used
- **Backend:** Python, Django
- **Frontend:** HTML, CSS, Bootstrap
- **Database:** SQLite
- **Tools:** VS Code, Git, GitHub

---

## 🧠 Recommendation Logic
- If the cart contains items → products from the same category are recommended
- If the cart is empty → random products are displayed

---

## 🗂️ Project Structure
Ecommerce_Django_AI/
│
├── ecommerce/ # Main project settings
├── store/ # App containing models, views, urls
├── templates/ # HTML templates
├── media/ # Product images
├── db.sqlite3 # Database
├── manage.py
├── requirements.txt
└── README.md


---

## ▶️ How to Run the Project
1. Clone the repository
2. Create a virtual environment
3. Install dependencies:
```bash
pip install -r requirements.txt

Run the server:
python manage.py runserver

Open browser and go to:
http://127.0.0.1:8000/

🔐 Admin Login

Admin panel: /admin

Admin can add categories and products

🚀 Future Enhancements

Payment gateway integration

Order history for users

Advanced AI/ML-based recommendations

📌 Conclusion

This project demonstrates the implementation of a complete E-commerce system using Django,
covering backend logic, frontend design, authentication, and database management.

Developed by Sayantan Maity
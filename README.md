# Home Grocery Inventory & Shopping Manager

A complete, user-friendly web application for managing household grocery items, shopping lists, purchase history, and expenses tracking.

## 📋 Features

### Core Features
- **Dashboard**: Overview of inventory status, low-stock items, shopping list, and monthly expenses
- **Grocery Inventory**: Add, edit, delete, and manage grocery items with categories, quantities, and prices
- **Shopping List**: Create and manage shopping lists with low-stock automatic suggestions
- **Purchase History**: Record purchases and automatically update inventory and prices
- **Expense Tracking**: Monitor and analyze grocery spending with charts and filters
- **Price History**: Track price changes for each grocery item over time
- **Reports**: Generate comprehensive reports on spending, inventory, and purchasing trends

### User Management
- User registration and login system
- Each user has their own isolated data
- Secure authentication and logout

### Data Visualization
- Category-wise expense charts
- Daily expense trends
- Most purchased items reports
- Low-stock alerts with visual indicators

### Responsive Design
- Works on desktop, tablet, and mobile devices
- Clean, modern UI with green color scheme
- Bootstrap 5 for responsive layouts
- Easy-to-use forms and navigation

## 🛠️ Technology Stack

- **Frontend**: HTML5, CSS3, JavaScript
- **UI Framework**: Bootstrap 5
- **Backend**: Python Django
- **Database**: SQLite3
- **Charts**: Chart.js
- **Icons**: Bootstrap Icons

## 📁 Project Structure

```
home_grocery_manager/
├── manage.py
├── db.sqlite3
│
├── home_grocery_manager/
│   ├── settings.py          # Django settings
│   ├── urls.py              # Main URL configuration
│   ├── wsgi.py              # WSGI application
│   └── __init__.py
│
├── grocery/
│   ├── migrations/          # Database migrations
│   ├── management/          # Custom management commands
│   │   └── commands/
│   │       └── init_categories.py
│   ├── templates/
│   │   └── grocery/
│   │       ├── base.html                    # Base template with navigation
│   │       ├── dashboard.html               # Dashboard
│   │       ├── inventory.html               # Inventory list
│   │       ├── add_grocery.html             # Add item form
│   │       ├── edit_grocery.html            # Edit item form
│   │       ├── delete_grocery.html          # Delete confirmation
│   │       ├── shopping_list.html           # Shopping list
│   │       ├── add_shopping_item.html       # Add shopping item
│   │       ├── delete_shopping_item.html    # Delete shopping item
│   │       ├── clear_shopping_list.html     # Clear completed items
│   │       ├── purchases.html               # Purchase history
│   │       ├── add_purchase.html            # Record purchase
│   │       ├── edit_purchase.html           # Edit purchase
│   │       ├── delete_purchase.html         # Delete purchase
│   │       ├── expenses.html                # Expense tracking
│   │       ├── price_history.html           # Price history
│   │       ├── reports.html                 # Reports
│   │       └── auth/
│   │           ├── login.html               # Login page
│   │           └── register.html            # Registration page
│   │
│   ├── static/
│   │   └── grocery/
│   │       ├── css/
│   │       │   └── style.css                # Custom styles
│   │       └── js/
│   │           └── script.js                # Custom scripts
│   │
│   ├── models.py            # Database models
│   ├── views.py             # View functions
│   ├── forms.py             # Django forms
│   ├── urls.py              # App URL configuration
│   ├── admin.py             # Admin configuration
│   ├── apps.py              # App configuration
│   └── __init__.py
│
└── README.md                # This file
```

## 📦 Installation & Setup

### Step 1: Create Virtual Environment

```bash
# On Windows
python -m venv venv

# On macOS/Linux
python3 -m venv venv
```

### Step 2: Activate Virtual Environment

```bash
# On Windows
venv\Scripts\activate

# On macOS/Linux
source venv/bin/activate
```

### Step 3: Install Django

```bash
pip install django
```

### Step 4: Navigate to Project Directory

```bash
cd "d:\project IBM"
```

### Step 5: Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 6: Initialize Categories

```bash
python manage.py init_categories
```

### Step 7: Create Superuser (Admin Account)

```bash
python manage.py createsuperuser
```

Follow the prompts to create an admin account:
- Username: (e.g., admin)
- Email: (e.g., admin@example.com)
- Password: (e.g., admin123)

### Step 8: Start Development Server

```bash
python manage.py runserver
```

## 🌐 Access the Application

### Main Application
- **URL**: http://127.0.0.1:8000/
- **Dashboard**: http://127.0.0.1:8000/ (after login)

### Registration & Login
- **Register**: http://127.0.0.1:8000/register/
- **Login**: http://127.0.0.1:8000/login/
- **Logout**: Available in navigation menu

### Admin Panel
- **URL**: http://127.0.0.1:8000/admin/
- **Username**: (Your superuser username)
- **Password**: (Your superuser password)

## 👤 Testing the Application

### Create a Test Account
1. Go to http://127.0.0.1:8000/register/
2. Create a new account with:
   - Username: testuser
   - Email: test@example.com
   - Password: testpass123

### Login with Test Account
1. Go to http://127.0.0.1:8000/login/
2. Enter username: testuser
3. Enter password: testpass123
4. Click Login

### Add Sample Data
1. Go to Dashboard → Add Grocery Item
2. Add items like:
   - Rice (Rice & Grains, 10 kg, ₹500)
   - Milk (Dairy, 5 L, ₹150)
   - Tomatoes (Vegetables, 2 kg, ₹80)
   - Apples (Fruits, 1 kg, ₹200)

### Test Features
- **Add Inventory**: Dashboard → Add Grocery
- **Record Purchase**: Dashboard → Record Purchase (updates inventory)
- **Shopping List**: Add items → Mark as purchased
- **View Expenses**: View spending by category and date
- **Check Reports**: Generate reports for specific months

## 📊 Database Models

### User (Django Built-in)
- Provided by Django's authentication system
- Stores username, password, email

### Category
- name: Category of grocery items
- created_at: Creation timestamp

### GroceryItem
- user: Foreign key to User
- name: Item name
- category: Foreign key to Category
- quantity: Current quantity
- unit: Unit of measurement (kg, L, Pcs, etc.)
- minimum_stock: Low stock threshold
- current_price: Latest price
- expiry_date: Expiration date (optional)
- created_at, updated_at: Timestamps

### Purchase
- user: Foreign key to User
- grocery_item: Foreign key to GroceryItem
- quantity: Quantity purchased
- price: Price per unit
- purchase_date: Date of purchase
- store_name: Store name (optional)
- created_at: Creation timestamp

### ShoppingListItem
- user: Foreign key to User
- grocery_item: Foreign key to GroceryItem (optional)
- item_name: Item name
- quantity: Required quantity
- unit: Unit of measurement
- status: pending/purchased
- created_at, updated_at: Timestamps

## 🔐 Security Features

- CSRF protection on all forms
- User authentication required for all pages
- Each user sees only their own data
- Password hashing with Django's built-in system
- Secure session management

## 📝 Available Categories

- Vegetables
- Fruits
- Dairy
- Rice & Grains
- Pulses
- Snacks
- Beverages
- Household
- Spices
- Oils & Condiments

## 🎯 Key Functionalities

### Low Stock Detection
- Items with quantity ≤ minimum_stock are marked as "Low Stock"
- Automatic suggestions to add to shopping list
- Visual warning badges on dashboard

### Purchase Recording
- Updates inventory quantity automatically
- Records purchase price for price history
- Tracks purchase date and store

### Expense Tracking
- Automatic calculation of expense = quantity × price
- Monthly and category-wise breakdowns
- Comparison with previous months
- Visual charts and statistics

### Shopping List Management
- Prevent duplicate entries
- Mark items as purchased
- Convert purchased items to actual purchases
- Clear completed items

## 🐛 Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'django'"
**Solution**: Install Django with `pip install django`

### Issue: "No such table: grocery_groceryitem"
**Solution**: Run migrations with:
```bash
python manage.py makemigrations
python manage.py migrate
```

### Issue: Login fails
**Solution**: Ensure you've created a user account or created a superuser

### Issue: Static files not loading
**Solution**: Run `python manage.py collectstatic`

## 📝 Notes

- The application uses SQLite, which is suitable for single-user and small-scale use
- For production, consider using PostgreSQL or MySQL
- All user data is stored in the database and persists between sessions
- To reset the database, delete `db.sqlite3` and run migrations again

## 🚀 Future Enhancements

- Barcode scanning for quick item addition
- Mobile app with offline support
- Budget alerts and spending limits
- Grocery recipes with automatic list generation
- Export reports to PDF/Excel
- Cloud backup and sync
- Multi-user household management
- Integration with online grocery stores

## 📄 License

This project is free to use and modify for educational purposes.

## 👨‍💻 Support

For issues or questions, refer to the Django documentation:
- https://docs.djangoproject.com/
- https://getbootstrap.com/docs/
- https://www.chartjs.org/docs/

---

**Happy Grocery Managing! 🎉**

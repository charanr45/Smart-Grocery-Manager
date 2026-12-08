import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'home_grocery_manager.settings')
django.setup()

from grocery.models import GroceryItem, Category
from django.contrib.auth.models import User
from decimal import Decimal
from datetime import datetime, timedelta

# Get the logged-in user (reddy)
user = User.objects.get(username='reddy')

# Get categories
household = Category.objects.get(name='Household')
vegetables = Category.objects.get(name='Vegetables')
fruits = Category.objects.get(name='Fruits')
dairy = Category.objects.get(name='Dairy')
snacks = Category.objects.get(name='Snacks')
beverages = Category.objects.get(name='Beverages')
spices = Category.objects.get(name='Spices')

# Items to add
items_data = [
    # Festival Items
    ('Decorative Lights', household, 2, 'Pcs', 5, Decimal('299.99'), datetime.now() + timedelta(days=365)),
    ('Festival Garland', household, 1, 'Pcs', 2, Decimal('150.00'), datetime.now() + timedelta(days=365)),
    ('Gift Boxes Set', household, 3, 'Pcs', 5, Decimal('200.00'), datetime.now() + timedelta(days=365)),
    
    # Vegetables (some low stock)
    ('Tomatoes', vegetables, Decimal('0.5'), 'kg', Decimal('2'), Decimal('35.00'), datetime.now() + timedelta(days=7)),
    ('Onions', vegetables, Decimal('1.5'), 'kg', Decimal('1'), Decimal('25.00'), datetime.now() + timedelta(days=30)),
    ('Potatoes', vegetables, Decimal('3'), 'kg', Decimal('2'), Decimal('20.00'), datetime.now() + timedelta(days=30)),
    ('Green Bell Peppers', vegetables, Decimal('0.25'), 'kg', Decimal('1'), Decimal('60.00'), datetime.now() + timedelta(days=10)),
    
    # Fruits
    ('Apples', fruits, Decimal('1'), 'kg', Decimal('2'), Decimal('120.00'), datetime.now() + timedelta(days=15)),
    ('Bananas', fruits, Decimal('2'), 'Pcs', Decimal('3'), Decimal('40.00'), datetime.now() + timedelta(days=5)),
    ('Oranges', fruits, Decimal('0.5'), 'kg', Decimal('1'), Decimal('80.00'), datetime.now() + timedelta(days=20)),
    
    # Dairy
    ('Milk (1L)', dairy, Decimal('0'), 'Pcs', Decimal('2'), Decimal('60.00'), datetime.now() + timedelta(days=3)),
    ('Yogurt', dairy, Decimal('2'), 'Pcs', Decimal('2'), Decimal('45.00'), datetime.now() + timedelta(days=7)),
    ('Cheese', dairy, Decimal('0.25'), 'kg', Decimal('1'), Decimal('500.00'), datetime.now() + timedelta(days=20)),
    
    # Snacks
    ('Chips (200g)', snacks, Decimal('0'), 'Pcs', Decimal('3'), Decimal('30.00'), datetime.now() + timedelta(days=180)),
    ('Cookies (500g)', snacks, Decimal('2'), 'Pcs', Decimal('2'), Decimal('75.00'), datetime.now() + timedelta(days=60)),
    ('Nuts Mix', snacks, Decimal('0.5'), 'kg', Decimal('1'), Decimal('450.00'), datetime.now() + timedelta(days=90)),
    
    # Beverages
    ('Tea (100g)', beverages, Decimal('1'), 'Pcs', Decimal('1'), Decimal('150.00'), datetime.now() + timedelta(days=365)),
    ('Coffee (500g)', beverages, Decimal('0'), 'Pcs', Decimal('1'), Decimal('350.00'), datetime.now() + timedelta(days=365)),
    ('Orange Juice (1L)', beverages, Decimal('1'), 'Pcs', Decimal('2'), Decimal('80.00'), datetime.now() + timedelta(days=10)),
    
    # Spices
    ('Black Pepper', spices, Decimal('0.1'), 'kg', Decimal('0.05'), Decimal('200.00'), datetime.now() + timedelta(days=365)),
    ('Turmeric Powder', spices, Decimal('0.2'), 'kg', Decimal('0.1'), Decimal('120.00'), datetime.now() + timedelta(days=365)),
]

print("Adding items to inventory...\n")
for name, category, qty, unit, min_stock, price, expiry in items_data:
    item, created = GroceryItem.objects.update_or_create(
        user=user,
        name=name,
        defaults={
            'quantity': qty,
            'unit': unit,
            'minimum_stock': min_stock,
            'current_price': price,
            'expiry_date': expiry.date(),
        }
    )
    status = "✓ Created" if created else "✓ Updated"
    low_stock = "🔴 LOW STOCK" if item.is_low_stock() else "✓"
    print(f"{status}: {name:30} | Qty: {qty:6} {unit:4} | Price: ₹{price:8} | {low_stock}")

print("\n✅ All items added successfully!")

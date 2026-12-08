from decimal import Decimal

from .models import Product, ShopItem


DEFAULT_SHOP_ITEMS = [
    ('Rice', 'Grains', 'kg', '25', '60'),
    ('Wheat Flour', 'Flour', 'kg', '20', '50'),
    ('Sugar', 'Staples', 'kg', '15', '45'),
    ('Salt', 'Staples', 'kg', '10', '25'),
    ('Toor Dal', 'Pulses', 'kg', '10', '140'),
    ('Moong Dal', 'Pulses', 'kg', '10', '130'),
    ('Chana Dal', 'Pulses', 'kg', '10', '100'),
    ('Cooking Oil', 'Oils', 'L', '10', '150'),
    ('Tea', 'Beverages', 'Pack', '15', '120'),
    ('Coffee', 'Beverages', 'Pack', '10', '180'),
    ('Milk', 'Dairy', 'Pack', '20', '30'),
    ('Biscuits', 'Biscuits', 'Pack', '25', '20'),
    ('Tomato', 'Vegetables', 'kg', '15', '40'),
    ('Potato', 'Vegetables', 'kg', '20', '35'),
    ('Onion', 'Vegetables', 'kg', '20', '40'),
    ('Banana', 'Fruits', 'Pcs', '30', '6'),
    ('Apple', 'Fruits', 'kg', '10', '180'),
    ('Turmeric Powder', 'Spices', 'Pack', '10', '45'),
    ('Red Chilli Powder', 'Spices', 'Pack', '10', '55'),
    ('Black Pepper', 'Spices', 'Pack', '5', '90'),
]


def seed_shop_items(shop):
    """Seed a new/empty shop once; existing inventory is never overwritten."""
    if shop.items.exists():
        return 0
    created = 0
    for name, _category_name, unit, quantity, price in DEFAULT_SHOP_ITEMS:
        product = Product.resolve_by_name(name)
        _, was_created = ShopItem.objects.get_or_create(
            shop=shop,
            product=product,
            product_name=product.name if product else name,
            unit=unit,
            defaults={
                'available_quantity': Decimal(quantity),
                'price': Decimal(price),
                'discount_type': 'none',
                'discount_value': Decimal('0'),
                'is_available': True,
            },
        )
        created += int(was_created)
    return created

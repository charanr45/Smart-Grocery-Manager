from decimal import Decimal
import re

from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


class Product(models.Model):
    """Canonical master record for grocery products and aliases across the app."""
    code = models.CharField(max_length=50, unique=True, blank=True, null=True)
    name = models.CharField(max_length=200)
    normalized_name = models.CharField(max_length=200, unique=True)
    aliases = models.JSONField(default=list, blank=True)
    default_unit = models.CharField(max_length=20, default='Pcs')
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name

    @property
    def canonical_unit(self):
        return self.default_unit

    @staticmethod
    def normalize_name(value):
        if value is None:
            return ''
        cleaned = str(value).strip().lower()
        cleaned = re.sub(r'\s*\(?\d+(?:\.\d+)?\s*(?:g|kg|kgs|kilo|kilogram|ml|l|litre|litres|liter|liters|pcs|pieces|piece|pack|packet|packets|bottle|bottles|box|boxes)\)?\s*$', '', cleaned)
        cleaned = cleaned.replace('&', ' and ')
        cleaned = ''.join(ch for ch in cleaned if ch.isalnum() or ch.isspace())
        return ' '.join(cleaned.split())

    @classmethod
    def resolve_by_name(cls, value):
        if value is None:
            return None
        normalized = cls.normalize_name(value)
        if not normalized:
            return None

        direct = cls.objects.filter(normalized_name=normalized).first()
        if direct is not None:
            return direct

        for product in cls.objects.all():
            if normalized == product.normalized_name:
                return product
            if normalized in product.canonical_aliases():
                return product
        return None

    def save(self, *args, **kwargs):
        self.normalized_name = self.normalize_name(self.name)
        if isinstance(self.aliases, str):
            parsed_aliases = [item.strip() for item in self.aliases.split(',') if item.strip()]
            self.aliases = parsed_aliases
        self.aliases = list(dict.fromkeys(self.aliases))
        super().save(*args, **kwargs)

    def canonical_aliases(self):
        values = []
        for alias in self.aliases or []:
            normalized = self.normalize_name(alias)
            if normalized and normalized not in values:
                values.append(normalized)
        return values


class Category(models.Model):
    """Category model for grocery items"""
    name = models.CharField(max_length=100, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['name']
        verbose_name_plural = 'Categories'

    def __str__(self):
        return self.name


class GroceryItem(models.Model):
    """Grocery Item model"""
    UNIT_CHOICES = [
        ('kg', 'Kilogram'),
        ('g', 'Gram'),
        ('L', 'Liter'),
        ('ml', 'Milliliter'),
        ('Pcs', 'Pieces'),
        ('Box', 'Box'),
        ('Bottle', 'Bottle'),
        ('Pack', 'Pack'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='grocery_items')
    product = models.ForeignKey('Product', on_delete=models.SET_NULL, null=True, blank=True, related_name='inventory_items')
    name = models.CharField(max_length=200)
    quantity = models.DecimalField(max_digits=10, decimal_places=2)
    unit = models.CharField(max_length=20, choices=UNIT_CHOICES)
    minimum_stock = models.DecimalField(max_digits=10, decimal_places=2)
    maximum_stock = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    stock_step = models.DecimalField(max_digits=10, decimal_places=2, default=1)
    current_price = models.DecimalField(max_digits=10, decimal_places=2)
    expiry_date = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-updated_at']
        unique_together = ('user', 'name')
        constraints = [
            models.UniqueConstraint(fields=['user', 'product'], condition=models.Q(product__isnull=False), name='unique_customer_product_inventory'),
        ]

    def __str__(self):
        return f"{self.name} ({self.quantity} {self.unit})"

    def is_low_stock(self):
        return self.quantity < self.minimum_stock

    def is_item_in_stock(self):
        return self.quantity >= self.minimum_stock

    def get_ideal_stock(self):
        return self.maximum_stock or self.minimum_stock * 3

    def get_stock_status(self):
        if self.quantity < self.minimum_stock:
            return 'low'
        if self.quantity < self.get_ideal_stock():
            return 'medium'
        return 'full'

    def get_stock_status_label(self):
        return self.get_stock_status().title()

    def get_total_value(self):
        return self.quantity * self.current_price


class Purchase(models.Model):
    """Purchase history model"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='purchases')
    product = models.ForeignKey('Product', on_delete=models.SET_NULL, null=True, blank=True, related_name='purchases')
    grocery_item = models.ForeignKey(GroceryItem, on_delete=models.CASCADE, related_name='purchases')
    quantity = models.DecimalField(max_digits=10, decimal_places=2)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    purchase_date = models.DateField(default=timezone.now)
    store_name = models.CharField(max_length=200, blank=True, null=True)
    source_shopping_item = models.OneToOneField(
        'ShoppingListItem',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='generated_purchase',
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-purchase_date', '-created_at']

    def __str__(self):
        return f"{self.grocery_item.name} - {self.quantity} {self.grocery_item.unit}"

    def get_total_price(self):
        return self.quantity * self.price


class ShoppingListItem(models.Model):
    """Shopping List Item model"""
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('purchased', 'Purchased'),
        ('in_stock', 'In Stock'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='shopping_list_items')
    product = models.ForeignKey('Product', on_delete=models.SET_NULL, null=True, blank=True, related_name='shopping_list_items')
    grocery_item = models.ForeignKey(GroceryItem, on_delete=models.SET_NULL, null=True, blank=True)
    item_name = models.CharField(max_length=200)
    quantity = models.DecimalField(max_digits=10, decimal_places=2)
    unit = models.CharField(max_length=20, default='Pcs')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['status', '-created_at']
        constraints = [
            models.UniqueConstraint(fields=['user', 'product'], condition=models.Q(product__isnull=False, status__in=['pending', 'in_stock']), name='unique_active_customer_product_shopping'),
        ]

    def __str__(self):
        return f"{self.item_name} - {self.quantity} {self.unit}"


class OrderGroup(models.Model):
    """User-defined grouped shopping order, tracked from creation to purchase."""
    STATUS_CHOICES = [
        ('open', 'Open'),
        ('bought', 'Bought'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='order_groups')
    group_name = models.CharField(max_length=200)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='open')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-updated_at', '-created_at']

    def __str__(self):
        return self.group_name


class OrderGroupItem(models.Model):
    """One shopping item within an order group."""
    order_group = models.ForeignKey(OrderGroup, on_delete=models.CASCADE, related_name='items')
    shopping_list_item = models.ForeignKey(ShoppingListItem, on_delete=models.SET_NULL, null=True, blank=True, related_name='order_group_items')
    product = models.ForeignKey('Product', on_delete=models.SET_NULL, null=True, blank=True, related_name='order_group_items')
    grocery_item = models.ForeignKey(GroceryItem, on_delete=models.SET_NULL, null=True, blank=True, related_name='order_group_items')
    item_name = models.CharField(max_length=200)
    quantity = models.DecimalField(max_digits=10, decimal_places=2)
    unit = models.CharField(max_length=20, default='Pcs')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['item_name']

    def __str__(self):
        return f"{self.item_name} - {self.quantity} {self.unit}"


class Recipe(models.Model):
    """Common household dish or recipe definitions used against the current inventory."""
    CATEGORY_CHOICES = [
        ('Breakfast', 'Breakfast'),
        ('Lunch', 'Lunch'),
        ('Dinner', 'Dinner'),
        ('Snacks', 'Snacks'),
        ('South Indian', 'South Indian'),
        ('North Indian', 'North Indian'),
        ('Vegetarian', 'Vegetarian'),
        ('Non-Vegetarian', 'Non-Vegetarian'),
        ('Quick Meals', 'Quick Meals'),
        ('Breads', 'Breads'),
        ('Rice', 'Rice'),
        ('Desserts', 'Desserts'),
        ('Street Food', 'Street Food'),
        ('Curries', 'Curries'),
        ('Biryani', 'Biryani'),
    ]

    name = models.CharField(max_length=200, unique=True)
    region = models.CharField(max_length=100, default='India')
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES, default='Dinner')
    is_vegetarian = models.BooleanField(default=True)
    description = models.TextField(blank=True)
    preparation_time = models.PositiveIntegerField(default=30)
    cooking_time = models.PositiveIntegerField(default=20)
    default_servings = models.PositiveIntegerField(default=2)
    image = models.URLField(blank=True, null=True)
    instructions = models.TextField(blank=True, default='')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name


class RecipeIngredient(models.Model):
    """Ingredient requirement for a recipe."""
    recipe = models.ForeignKey(Recipe, on_delete=models.CASCADE, related_name='ingredients')
    product = models.ForeignKey('Product', on_delete=models.SET_NULL, null=True, blank=True, related_name='recipe_ingredients')
    ingredient_name = models.CharField(max_length=200)
    quantity = models.DecimalField(max_digits=10, decimal_places=2)
    unit = models.CharField(max_length=20, default='g')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['ingredient_name']

    def __str__(self):
        return f"{self.recipe.name} - {self.ingredient_name} ({self.quantity} {self.unit})"


class Shop(models.Model):
    """A grocery shop with contact details and location."""
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='shops', null=True, blank=True)
    name = models.CharField(max_length=200)
    address = models.CharField(max_length=255, blank=True)
    city = models.CharField(max_length=100, blank=True)
    latitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    phone_number = models.CharField(max_length=30, blank=True, null=True)
    rating = models.DecimalField(max_digits=3, decimal_places=2, default=0)
    active = models.BooleanField(default=True)
    preferred_contact_method = models.CharField(max_length=20, choices=[('whatsapp', 'WhatsApp'), ('sms', 'SMS'), ('both', 'Both')], default='whatsapp', blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name


class CustomerProfile(models.Model):
    """Saved coordinates for a customer using the local marketplace."""
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='customer_profile')
    latitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    address = models.CharField(max_length=255, blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    def clean(self):
        from django.core.exceptions import ValidationError
        if self.latitude is not None and not Decimal('-90') <= self.latitude <= Decimal('90'):
            raise ValidationError({'latitude': 'Latitude must be between -90 and 90.'})
        if self.longitude is not None and not Decimal('-180') <= self.longitude <= Decimal('180'):
            raise ValidationError({'longitude': 'Longitude must be between -180 and 180.'})
        if (self.latitude is None) != (self.longitude is None):
            raise ValidationError('Latitude and longitude must be supplied together.')


class ShopItem(models.Model):
    """Inventory owned by one shop; historical orders copy its prices."""
    DISCOUNT_CHOICES = [('none', 'No discount'), ('percent', 'Percentage'), ('fixed', 'Fixed amount')]
    shop = models.ForeignKey(Shop, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey('Product', on_delete=models.SET_NULL, null=True, blank=True, related_name='shop_items')
    product_name = models.CharField(max_length=200)
    unit = models.CharField(max_length=20, choices=GroceryItem.UNIT_CHOICES)
    available_quantity = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    discount_type = models.CharField(max_length=10, choices=DISCOUNT_CHOICES, default='none')
    discount_value = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    is_available = models.BooleanField(default=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['shop', 'product_name', 'unit'], name='unique_shop_product_unit'),
            models.UniqueConstraint(fields=['shop', 'product'], condition=models.Q(product__isnull=False), name='unique_shop_product_master'),
        ]
        ordering = ['product_name']

    def clean(self):
        from django.core.exceptions import ValidationError
        if self.available_quantity < 0 or self.price < 0 or self.discount_value < 0:
            raise ValidationError('Quantity, price, and discount cannot be negative.')
        if self.discount_type == 'percent' and self.discount_value > 100:
            raise ValidationError({'discount_value': 'Percentage discount cannot exceed 100.'})
        if self.discount_type == 'fixed' and self.discount_value > self.price:
            raise ValidationError({'discount_value': 'Fixed discount cannot exceed the item price.'})
        if self.final_unit_price < 0:
            raise ValidationError({'discount_value': 'Discount cannot make the final price negative.'})

    def save(self, *args, **kwargs):
        self.full_clean()
        return super().save(*args, **kwargs)

    @property
    def final_unit_price(self):
        if self.discount_type == 'percent':
            return (self.price * (Decimal('100') - self.discount_value) / Decimal('100')).quantize(Decimal('0.01'))
        if self.discount_type == 'fixed':
            return max(Decimal('0'), self.price - self.discount_value)
        return self.price


class MarketplaceOrder(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'), ('processing', 'Processing'),
        ('waiting_confirmation', 'Waiting for Confirmation'), ('confirmed', 'Confirmed'),
        ('partially_available', 'Partially Available'), ('unavailable', 'Unavailable'),
        ('ready', 'Ready'), ('completed', 'Completed'), ('cancelled', 'Cancelled'),
    ]
    customer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='marketplace_orders')
    shop = models.ForeignKey(Shop, on_delete=models.PROTECT, related_name='marketplace_orders')
    parent_order = models.ForeignKey('self', null=True, blank=True, on_delete=models.SET_NULL, related_name='processed_orders')
    status = models.CharField(max_length=30, choices=STATUS_CHOICES, default='pending')
    subtotal = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    discount = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    total = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    inventory_applied_at = models.DateTimeField(null=True, blank=True)


class MarketplaceOrderItem(models.Model):
    STATUS_CHOICES = [
        ('requested', 'Requested'),
        ('available', 'Available'),
        ('partially_available', 'Partially Available'),
        ('unavailable', 'Unavailable'),
        ('completed', 'Completed'),
    ]

    order = models.ForeignKey(MarketplaceOrder, on_delete=models.CASCADE, related_name='items')
    shop_item = models.ForeignKey(ShopItem, null=True, blank=True, on_delete=models.SET_NULL)
    product = models.ForeignKey('Product', on_delete=models.SET_NULL, null=True, blank=True, related_name='marketplace_order_items')
    product_name = models.CharField(max_length=200)
    quantity = models.DecimalField(max_digits=10, decimal_places=2)
    confirmed_quantity = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    remaining_quantity = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    unit = models.CharField(max_length=20)
    original_price = models.DecimalField(max_digits=10, decimal_places=2)
    discount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    final_unit_price = models.DecimalField(max_digits=10, decimal_places=2)
    total_price = models.DecimalField(max_digits=12, decimal_places=2)
    availability_status = models.CharField(max_length=20, default='requested')
    status = models.CharField(max_length=25, choices=STATUS_CHOICES, default='requested')
    source_order_item = models.ForeignKey('self', null=True, blank=True, on_delete=models.SET_NULL, related_name='transferred_order_items')
    transferred_to_order_item = models.ForeignKey('self', null=True, blank=True, on_delete=models.SET_NULL, related_name='source_order_item_link')


class OrderContact(models.Model):
    """Communication record associated with a customer order."""
    CONTACT_CHOICES = [
        ('whatsapp', 'WhatsApp'),
        ('sms', 'SMS'),
    ]
    STATUS_CHOICES = [
        ('ready', 'Ready'),
        ('opened', 'Opened'),
        ('sent', 'Sent'),
        ('delivered', 'Delivered'),
        ('read', 'Read'),
        ('failed', 'Failed'),
    ]

    order = models.ForeignKey(OrderGroup, on_delete=models.CASCADE, related_name='communications')
    shop = models.ForeignKey(Shop, on_delete=models.SET_NULL, null=True, blank=True, related_name='order_contacts')
    customer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='sent_order_contacts')
    phone_number = models.CharField(max_length=30)
    contact_method = models.CharField(max_length=20, choices=CONTACT_CHOICES, default='whatsapp')
    message = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='ready')
    provider_message_id = models.CharField(max_length=200, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.contact_method.upper()} for {self.order}'


class Collection(models.Model):
    """Festival/Theme-based Collections with pre-defined items for small families"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='collections')
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    occasion = models.CharField(max_length=100)  # e.g., Diwali, Christmas, Wedding
    family_size = models.CharField(max_length=50)  # e.g., 4-5 members
    total_budget = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} - {self.occasion}"

    def get_items_count(self):
        return self.items.count()

    def get_total_estimated_cost(self):
        return sum(item.estimated_price * item.quantity for item in self.items.all())


class CollectionItem(models.Model):
    """Items within a Collection"""
    collection = models.ForeignKey(Collection, on_delete=models.CASCADE, related_name='items')
    name = models.CharField(max_length=200)
    quantity = models.DecimalField(max_digits=10, decimal_places=2)
    unit = models.CharField(max_length=20)
    estimated_price = models.DecimalField(max_digits=10, decimal_places=2)
    category = models.CharField(max_length=100)
    reason = models.CharField(max_length=255, blank=True)  # Why this item is recommended
    is_bought = models.BooleanField(default=False)

    class Meta:
        ordering = ['category', 'name']

    def __str__(self):
        return f"{self.name} ({self.quantity} {self.unit})"

    def get_total_price(self):
        return self.quantity * self.estimated_price

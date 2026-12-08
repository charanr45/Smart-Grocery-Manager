from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .contact_services import is_valid_phone_number, normalize_phone_number
from .recipe_logic import parse_quantity_unit, clean_shopping_item_name
from .models import GroceryItem, Product, Purchase, ShoppingListItem, Collection, CollectionItem, Shop, ShopItem


class UserRegisterForm(UserCreationForm):
    """User registration form"""
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Enter your email'})
    )
    username = forms.CharField(
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter username'})
    )
    password1 = forms.CharField(
        label='Password',
        widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Enter password'})
    )
    password2 = forms.CharField(
        label='Confirm Password',
        widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Confirm password'})
    )

    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2')

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError('This email is already registered.')
        return email


class GroceryItemForm(forms.ModelForm):
    """Form for adding/editing grocery items"""
    class Meta:
        model = GroceryItem
        fields = ['name', 'quantity', 'unit', 'minimum_stock', 'maximum_stock', 'stock_step', 'current_price', 'expiry_date']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter item name'
            }),
            'quantity': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '0.00',
                'step': '0.01'
            }),
            'unit': forms.Select(attrs={
                'class': 'form-select'
            }),
            'minimum_stock': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '0.00',
                'step': '0.01'
            }),
            'maximum_stock': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ideal stock level',
                'step': '0.01',
                'min': '0'
            }),
            'stock_step': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '0.20 for kg, 1 for Pcs',
                'step': '0.01',
                'min': '0.01'
            }),
            'current_price': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '0.00',
                'step': '0.01'
            }),
            'expiry_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
        }

    def clean(self):
        cleaned = super().clean()
        product = Product.resolve_by_name(cleaned.get('name'))
        if product:
            cleaned['product'] = product
            cleaned['name'] = product.name
            cleaned['unit'] = product.canonical_unit
        return cleaned

    def save(self, commit=True):
        item = super().save(commit=False)
        item.product = self.cleaned_data.get('product')
        if item.product:
            item.name = item.product.name
            item.unit = item.product.canonical_unit
        if commit:
            item.save()
        return item

    def clean_expiry_date(self):
        expiry_date = self.cleaned_data.get('expiry_date')
        return expiry_date

    def clean_quantity(self):
        quantity = self.cleaned_data.get('quantity')
        if quantity and quantity < 0:
            raise forms.ValidationError('Quantity cannot be negative.')
        return quantity

    def clean_minimum_stock(self):
        minimum_stock = self.cleaned_data.get('minimum_stock')
        if minimum_stock and minimum_stock < 0:
            raise forms.ValidationError('Minimum stock cannot be negative.')
        return minimum_stock

    def clean_current_price(self):
        current_price = self.cleaned_data.get('current_price')
        if current_price and current_price < 0:
            raise forms.ValidationError('Price cannot be negative.')
        return current_price

    def clean(self):
        cleaned_data = super().clean()
        minimum_stock = cleaned_data.get('minimum_stock')
        maximum_stock = cleaned_data.get('maximum_stock')
        if maximum_stock is not None and minimum_stock is not None and maximum_stock <= minimum_stock:
            self.add_error('maximum_stock', 'Ideal stock must be greater than minimum stock.')
        if cleaned_data.get('stock_step') is not None and cleaned_data['stock_step'] <= 0:
            self.add_error('stock_step', 'Stock step must be greater than 0.')
        return cleaned_data


class PurchaseForm(forms.ModelForm):
    """Form for adding/editing purchases"""
    class Meta:
        model = Purchase
        fields = ['grocery_item', 'quantity', 'price', 'purchase_date', 'store_name']
        widgets = {
            'grocery_item': forms.Select(attrs={
                'class': 'form-select'
            }),
            'quantity': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '0.00',
                'step': '0.01'
            }),
            'price': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '0.00',
                'step': '0.01'
            }),
            'purchase_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
            'store_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter store name (optional)'
            }),
        }

    def clean_quantity(self):
        quantity = self.cleaned_data.get('quantity')
        if quantity and quantity <= 0:
            raise forms.ValidationError('Quantity must be greater than 0.')
        return quantity

    def clean_price(self):
        price = self.cleaned_data.get('price')
        if price and price < 0:
            raise forms.ValidationError('Price cannot be negative.')
        return price

    def clean(self):
        cleaned = super().clean()
        grocery_item = cleaned.get('grocery_item')
        if grocery_item and grocery_item.product:
            cleaned['product'] = grocery_item.product
        return cleaned

    def save(self, commit=True):
        purchase = super().save(commit=False)
        purchase.product = self.cleaned_data.get('product') or purchase.grocery_item.product
        if commit:
            purchase.save()
        return purchase


class ShoppingListItemForm(forms.ModelForm):
    """Form for adding/editing shopping list items"""
    item_name = forms.CharField(required=False, widget=forms.TextInput(attrs={
        'class': 'form-control',
        'placeholder': 'Enter item name'
    }))
    grocery_item = forms.ModelChoiceField(
        queryset=GroceryItem.objects.none(),
        required=False,
        widget=forms.Select(attrs={
            'class': 'form-select'
        })
    )
    product = forms.ModelChoiceField(
        queryset=Product.objects.filter(is_active=True).order_by('name'),
        required=False,
        widget=forms.Select(attrs={'class': 'form-select'}),
    )
    quantity_input = forms.CharField(
        label='Quantity',
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Example: 500 g, 2 kg, 1 litre, 5 packets',
        }),
    )

    class Meta:
        model = ShoppingListItem
        fields = ['product', 'grocery_item', 'item_name']
        widgets = {
            'item_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter item name'
            }),
        }

    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)
        if user:
            self.fields['grocery_item'].queryset = GroceryItem.objects.filter(user=user).order_by('name')
        if self.instance and self.instance.pk:
            self.initial['quantity_input'] = f'{self.instance.quantity:g} {self.instance.unit}'
            self.initial['product'] = self.instance.product_id

    def clean(self):
        cleaned_data = super().clean()
        item_name = cleaned_data.get('item_name')
        grocery_item = cleaned_data.get('grocery_item')
        product = cleaned_data.get('product')
        if not item_name and grocery_item:
            item_name = grocery_item.name
        if not product:
            product = grocery_item.product if grocery_item else Product.resolve_by_name(item_name)
        if product:
            cleaned_data['product'] = product
            item_name = product.name
        name_data = clean_shopping_item_name(item_name)
        if name_data['name']:
            cleaned_data['item_name'] = name_data['name']
        quantity_input = cleaned_data.get('quantity_input', '').strip()
        if not quantity_input and self.data.get('quantity') and self.data.get('unit'):
            quantity_input = f"{self.data.get('quantity')} {self.data.get('unit')}"
        try:
            parsed = parse_quantity_unit(quantity_input)
        except (TypeError, ValueError, ArithmeticError) as error:
            if name_data['quantity'] is None:
                self.add_error('quantity_input', str(error))
            else:
                parsed = name_data
        if name_data['quantity'] is not None and quantity_input in {'1', '1.0'}:
            parsed = name_data
        if 'parsed' in locals():
            cleaned_data['quantity'] = parsed['quantity']
            cleaned_data['unit'] = product.canonical_unit if product else parsed['unit']

        if not cleaned_data.get('item_name') and not grocery_item:
            raise forms.ValidationError('Please enter an item name or select from inventory.')
        return cleaned_data

    def save(self, commit=True):
        item = super().save(commit=False)
        product = self.cleaned_data.get('product')
        item.product = product
        item.item_name = product.name if product else self.cleaned_data['item_name'] or self.cleaned_data['grocery_item'].name
        item.quantity = self.cleaned_data['quantity']
        item.unit = product.canonical_unit if product else self.cleaned_data['unit']
        if commit:
            item.save()
        return item


class OrderContactForm(forms.Form):
    """Simple form to collect the destination phone number and preferred communication method."""
    phone_number = forms.CharField(
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': '+91 9876543210',
        }),
        label='Phone Number'
    )
    contact_method = forms.ChoiceField(
        choices=[('whatsapp', 'WhatsApp'), ('sms', 'SMS')],
        initial='whatsapp',
        widget=forms.RadioSelect,
        required=True,
    )

    def clean_phone_number(self):
        value = self.cleaned_data.get('phone_number')
        if not value or not is_valid_phone_number(value):
            raise forms.ValidationError('Please enter a valid phone number.')
        return normalize_phone_number(value)


class SearchForm(forms.Form):
    """Simple search form"""
    query = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Search...'
        })
    )


class ExpenseFilterForm(forms.Form):
    """Form for filtering expenses"""
    MONTH_CHOICES = [
        ('', 'All Months'),
        ('01', 'January'),
        ('02', 'February'),
        ('03', 'March'),
        ('04', 'April'),
        ('05', 'May'),
        ('06', 'June'),
        ('07', 'July'),
        ('08', 'August'),
        ('09', 'September'),
        ('10', 'October'),
        ('11', 'November'),
        ('12', 'December'),
    ]

    month = forms.ChoiceField(
        choices=MONTH_CHOICES,
        required=False,
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    year = forms.IntegerField(
        required=False,
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'placeholder': 'Year'
        })
    )
class CollectionForm(forms.ModelForm):
    class Meta:
        model = Collection
        fields = ['name', 'description', 'occasion', 'family_size', 'total_budget']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Weekly family basket'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'What is this collection for?'}),
            'occasion': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Weekly shopping'}),
            'family_size': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '2-4 members'}),
            'total_budget': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'min': '0'}),
        }


class CollectionItemForm(forms.ModelForm):
    class Meta:
        model = CollectionItem
        fields = ['name', 'quantity', 'unit', 'estimated_price', 'reason']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Tomatoes'}),
            'quantity': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'min': '0.01'}),
            'unit': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'kg'}),
            'estimated_price': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'min': '0'}),
            'reason': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Optional note'}),
        }


class LocationForm(forms.Form):
    latitude = forms.DecimalField(min_value=-90, max_value=90, max_digits=9, decimal_places=6)
    longitude = forms.DecimalField(min_value=-180, max_value=180, max_digits=9, decimal_places=6)
    address = forms.CharField(required=False, max_length=255)


class ShopItemForm(forms.ModelForm):
    product = forms.ModelChoiceField(
        queryset=Product.objects.filter(is_active=True).order_by('name'),
        required=False,
        widget=forms.Select(attrs={'class': 'form-select'}),
    )

    class Meta:
        model = ShopItem
        fields = ['product', 'product_name', 'unit', 'available_quantity', 'price', 'discount_type', 'discount_value', 'is_available']
        widgets = {'available_quantity': forms.NumberInput(attrs={'min': '0', 'step': '0.01'}), 'price': forms.NumberInput(attrs={'min': '0', 'step': '0.01'}), 'discount_value': forms.NumberInput(attrs={'min': '0', 'step': '0.01'})}

    def clean(self):
        cleaned = super().clean()
        product = cleaned.get('product') or Product.resolve_by_name(cleaned.get('product_name'))
        if product:
            cleaned['product'] = product
            cleaned['product_name'] = product.name
            cleaned['unit'] = product.canonical_unit
        item = ShopItem(**cleaned)
        try:
            item.clean()
        except forms.ValidationError as error:
            raise error
        return cleaned


class ShopProfileForm(forms.ModelForm):
    class Meta:
        model = Shop
        fields = ['name', 'address', 'city', 'phone_number', 'latitude', 'longitude']
        widgets = {
            'latitude': forms.NumberInput(attrs={'step': 'any'}),
            'longitude': forms.NumberInput(attrs={'step': 'any'}),
        }

    def clean(self):
        cleaned = super().clean()
        latitude = cleaned.get('latitude')
        longitude = cleaned.get('longitude')
        if (latitude is None) != (longitude is None):
            raise forms.ValidationError('Latitude and longitude must be supplied together.')
        if latitude is not None and not -90 <= latitude <= 90:
            self.add_error('latitude', 'Latitude must be between -90 and 90.')
        if longitude is not None and not -180 <= longitude <= 180:
            self.add_error('longitude', 'Longitude must be between -180 and 180.')
        return cleaned

from datetime import timedelta
from decimal import Decimal, InvalidOperation
import re

from django.db.models import Q
from django.utils import timezone

from .models import GroceryItem, Product, ShoppingListItem


UNIT_ALIASES = {
    'kg': 'kg',
    'kilogram': 'kg',
    'kilograms': 'kg',
    'g': 'g',
    'gram': 'g',
    'grams': 'g',
    'litre': 'litre',
    'liter': 'litre',
    'litres': 'litre',
    'liters': 'litre',
    'l': 'litre',
    'ml': 'ml',
    'milliliter': 'ml',
    'millilitre': 'ml',
    'milliliters': 'ml',
    'millilitres': 'ml',
    'piece': 'pieces',
    'pieces': 'pieces',
    'pcs': 'pieces',
    'pc': 'pieces',
    'packet': 'packets',
    'packets': 'packets',
    'pack': 'packets',
    'bottle': 'bottles',
    'bottles': 'bottles',
    'box': 'boxes',
    'boxes': 'boxes',
    'clove': 'pieces',
    'cloves': 'pieces',
    'tbsp': 'tbsp',
    'tablespoon': 'tbsp',
    'tablespoons': 'tbsp',
    'tsp': 'tsp',
    'teaspoon': 'tsp',
    'teaspoons': 'tsp',
}

PARSER_UNIT_CANONICAL = {
    'g': 'g', 'gram': 'g', 'grams': 'g', 'gm': 'g', 'gms': 'g',
    'kg': 'kg', 'kgs': 'kg', 'kilo': 'kg', 'kilos': 'kg', 'kilogram': 'kg', 'kilograms': 'kg',
    'l': 'litre', 'ltr': 'litre', 'litre': 'litre', 'litres': 'litre', 'liter': 'litre', 'liters': 'litre',
    'ml': 'ml', 'milliliter': 'ml', 'milliliters': 'ml', 'millilitre': 'ml', 'millilitres': 'ml',
    'packet': 'packet', 'packets': 'packet', 'pkt': 'packet', 'pkts': 'packet',
    'piece': 'piece', 'pieces': 'piece', 'pc': 'piece', 'pcs': 'piece',
    'bottle': 'bottle', 'bottles': 'bottle', 'box': 'box', 'boxes': 'box',
}

_QUANTITY_UNIT_PATTERN = re.compile(r'^\s*(?P<quantity>-?\d+(?:\.\d+)?)\s*(?P<unit>[A-Za-z][A-Za-z ]*)\s*$', re.IGNORECASE)
_EMBEDDED_QUANTITY_PATTERN = re.compile(
    r'^(?P<name>.*?)(?:\s*\(\s*)?(?P<quantity>\d+(?:\.\d+)?)\s*(?P<unit>g|gms?|grams?|kgs?|kilos?|kilograms?|l|ltr|litres?|liters?|ml|packets?|pkts?|pkt|pieces?|pcs?|pc|bottles?|boxes?)(?:\s*\))?\s*$',
    re.IGNORECASE,
)

UNIT_CONVERSIONS = {
    'kg': {'g': Decimal('1000')},
    'g': {'kg': Decimal('0.001')},
    'litre': {'ml': Decimal('1000')},
    'ml': {'litre': Decimal('0.001')},
    'tbsp': {'tsp': Decimal('3')},
    'tsp': {'tbsp': Decimal('1') / Decimal('3')},
    'pieces': {'pieces': Decimal('1')},
    'packets': {'packets': Decimal('1')},
    'bottles': {'bottles': Decimal('1')},
    'boxes': {'boxes': Decimal('1')},
}

COMMON_NAME_MAP = {
    'tomatoes': 'tomato',
    'tomato': 'tomato',
    'onions': 'onion',
    'onion': 'onion',
    'potatoes': 'potato',
    'potato': 'potato',
    'carrots': 'carrot',
    'carrot': 'carrot',
    'beans': 'bean',
    'bean': 'bean',
    'peas': 'pea',
    'pea': 'pea',
    'rice': 'rice',
    'paneer': 'paneer',
    'garlic': 'garlic',
    'ginger': 'ginger',
    'chilli': 'chili',
    'chili': 'chili',
    'chilies': 'chili',
    'capsicum': 'capsicum',
    'bell pepper': 'bell pepper',
    'mushrooms': 'mushroom',
    'mushroom': 'mushroom',
    'cabbage': 'cabbage',
    'spinach': 'spinach',
    'broccoli': 'broccoli',
    'cucumber': 'cucumber',
    'okra': 'okra',
}


def normalize_unit(unit):
    if unit is None:
        return ''
    cleaned = str(unit).strip().lower().replace(' ', '')
    return UNIT_ALIASES.get(cleaned, cleaned)


def parse_quantity_unit(value):
    """Parse a single user-entered quantity such as ``500 g`` or ``2 packets``."""
    match = _QUANTITY_UNIT_PATTERN.match(str(value or ''))
    if not match:
        raise ValueError('Enter quantity and unit, for example: 500 g or 2 kg.')
    quantity = Decimal(match.group('quantity'))
    if quantity < 0:
        raise ValueError('Quantity cannot be negative.')
    raw_unit = ' '.join(match.group('unit').lower().split())
    unit = PARSER_UNIT_CANONICAL.get(raw_unit, normalize_unit(raw_unit))
    if not unit:
        raise ValueError('Enter quantity and unit, for example: 500 g or 2 kg.')
    return {'quantity': quantity, 'unit': unit}


def clean_shopping_item_name(value):
    """Remove a recognized trailing quantity from legacy item names only."""
    cleaned = ' '.join(str(value or '').strip().split())
    match = _EMBEDDED_QUANTITY_PATTERN.match(cleaned)
    if not match or not match.group('name').strip():
        return {'name': cleaned, 'quantity': None, 'unit': None}
    parsed = parse_quantity_unit(f"{match.group('quantity')} {match.group('unit')}")
    return {'name': ' '.join(match.group('name').strip().split()), 'quantity': parsed['quantity'], 'unit': parsed['unit']}


def canonicalize_name(name):
    if not name:
        return ''
    cleaned = str(name).strip().lower()
    cleaned = cleaned.replace('&', ' and ')
    cleaned = ''.join(ch for ch in cleaned if ch.isalnum() or ch.isspace())
    cleaned = ' '.join(cleaned.split())
    for variant, canonical in COMMON_NAME_MAP.items():
        if cleaned == variant:
            return canonical
    if cleaned.endswith('s') and len(cleaned) > 3:
        singular = cleaned[:-1]
        if singular in COMMON_NAME_MAP:
            return COMMON_NAME_MAP[singular]
    return cleaned


def convert_quantity(quantity, from_unit, to_unit):
    try:
        amount = Decimal(str(quantity))
    except (TypeError, InvalidOperation):
        return None

    normalized_from = normalize_unit(from_unit)
    normalized_to = normalize_unit(to_unit)
    if normalized_from == normalized_to:
        return amount

    if normalized_from not in UNIT_CONVERSIONS or normalized_to not in UNIT_CONVERSIONS.get(normalized_from, {}):
        if normalized_from in ['pieces', 'packets', 'bottles'] and normalized_to in ['pieces', 'packets', 'bottles']:
            return amount
        return None

    factor = UNIT_CONVERSIONS[normalized_from].get(normalized_to)
    if factor is None:
        return None
    return amount * factor


def find_matching_inventory_item(user, ingredient_name):
    product = Product.resolve_by_name(ingredient_name)
    if product:
        item = GroceryItem.objects.filter(user=user, product=product).first()
        if item is not None:
            return item
    query_name = canonicalize_name(ingredient_name)
    if not query_name:
        return None

    items = GroceryItem.objects.filter(user=user)
    for item in items:
        item_name = canonicalize_name(item.product.name if item.product else item.name)
        if item_name == query_name:
            return item
        if query_name in item_name or item_name in query_name:
            return item
    return None


def scale_quantity(quantity, servings, default_servings):
    if not default_servings or default_servings <= 0:
        return Decimal(str(quantity))
    factor = Decimal(str(servings)) / Decimal(str(default_servings))
    return Decimal(str(quantity)) * factor


def get_recipe_ingredient_status(user, recipe, recipe_ingredient, servings):
    required_amount = scale_quantity(recipe_ingredient.quantity, servings, recipe.default_servings)
    normalized_required_unit = normalize_unit(recipe_ingredient.unit)
    item = find_matching_inventory_item(user, recipe_ingredient.ingredient_name)

    if item is None:
        return {
            'ingredient_name': recipe_ingredient.ingredient_name,
            'required_quantity': required_amount,
            'required_unit': normalized_required_unit or recipe_ingredient.unit,
            'available_quantity': Decimal('0'),
            'available_unit': '',
            'inventory_name': '',
            'status': 'missing',
            'missing_quantity': required_amount,
            'missing_unit': normalized_required_unit or recipe_ingredient.unit,
            'needs_conversion': False,
            'message': 'Ingredient is not available in inventory.',
            'grocery_item': None,
        }

    available_quantity = Decimal(str(item.quantity))
    available_unit = normalize_unit(item.unit)
    converted_required = convert_quantity(required_amount, recipe_ingredient.unit, item.unit)

    if converted_required is None:
        return {
            'ingredient_name': recipe_ingredient.ingredient_name,
            'required_quantity': required_amount,
            'required_unit': normalized_required_unit or recipe_ingredient.unit,
            'available_quantity': available_quantity,
            'available_unit': available_unit,
            'inventory_name': item.name,
            'status': 'conversion_required',
            'missing_quantity': None,
            'missing_unit': None,
            'needs_conversion': True,
            'message': 'Unit conversion required',
            'grocery_item': item,
        }

    if converted_required <= available_quantity:
        status = 'available'
        missing_quantity = Decimal('0')
        message = 'Available'
    elif available_quantity > 0:
        status = 'partially_available'
        missing_quantity = converted_required - available_quantity
        message = 'Partially available'
    else:
        status = 'missing'
        missing_quantity = converted_required
        message = 'Missing'

    return {
        'ingredient_name': recipe_ingredient.ingredient_name,
        'required_quantity': required_amount,
        'required_unit': normalized_required_unit or recipe_ingredient.unit,
        'available_quantity': available_quantity,
        'available_unit': available_unit,
        'inventory_name': item.name,
        'status': status,
        'missing_quantity': missing_quantity,
        'missing_unit': item.unit,
        'needs_conversion': False,
        'message': message,
        'grocery_item': item,
    }


def build_recipe_inventory_summary(user, recipe, servings):
    rows = []
    for ingredient in recipe.ingredients.order_by('id'):
        rows.append(get_recipe_ingredient_status(user, recipe, ingredient, servings))
    return rows


def add_missing_recipe_items_to_shopping_list(user, recipe, servings):
    comparison = build_recipe_inventory_summary(user, recipe, servings)
    created = []
    updated = []

    for row in comparison:
        if row['status'] == 'available':
            continue
        if row['needs_conversion']:
            continue

        grocery_item = row['grocery_item']
        required = row['required_quantity']
        available = row['available_quantity']
        missing = max(Decimal('0'), required if grocery_item is None else row['missing_quantity'])
        if not missing or missing <= 0:
            continue

        if grocery_item is not None:
            existing = ShoppingListItem.objects.filter(
                user=user,
                status__in=['pending', 'in_stock'],
            ).filter(Q(product=grocery_item.product) | Q(grocery_item=grocery_item) | Q(item_name__iexact=grocery_item.name)).first()
            if existing:
                desired_quantity = max(Decimal(str(existing.quantity)), Decimal(str(missing)))
                now = timezone.now() + timedelta(microseconds=1)
                ShoppingListItem.objects.filter(pk=existing.pk, user=user).update(
                    quantity=desired_quantity,
                    unit=grocery_item.unit,
                    status='pending',
                    updated_at=now,
                )
                existing.refresh_from_db()
                updated.append(existing)
            else:
                item = ShoppingListItem.objects.create(
                    user=user,
                    product=grocery_item.product,
                    grocery_item=grocery_item,
                    item_name=grocery_item.name,
                    quantity=missing,
                    unit=grocery_item.unit,
                    status='pending',
                )
                created.append(item)
        else:
            ingredient_name = row['ingredient_name']
            product = Product.resolve_by_name(ingredient_name)
            existing = ShoppingListItem.objects.filter(
                user=user,
                status__in=['pending', 'in_stock'],
            ).filter(Q(product=product) | Q(item_name__iexact=ingredient_name)).first()
            if existing:
                desired_quantity = max(Decimal(str(existing.quantity)), Decimal(str(missing)))
                now = timezone.now() + timedelta(microseconds=1)
                ShoppingListItem.objects.filter(pk=existing.pk, user=user).update(
                    quantity=desired_quantity,
                    unit=row['required_unit'] if row['required_unit'] else existing.unit,
                    status='pending',
                    updated_at=now,
                )
                existing.refresh_from_db()
                updated.append(existing)
            else:
                item = ShoppingListItem.objects.create(
                    user=user,
                    product=product,
                    grocery_item=None,
                    item_name=product.name if product else ingredient_name,
                    quantity=missing,
                    unit=row['required_unit'] or 'g',
                    status='pending',
                )
                created.append(item)

    return {'created': created, 'updated': updated}


def cook_recipe(user, recipe, servings):
    comparison = build_recipe_inventory_summary(user, recipe, servings)
    updated_items = []

    for row in comparison:
        item = row['grocery_item']
        if item is None:
            continue

        required = row['required_quantity']
        available = Decimal(str(item.quantity))
        if row['needs_conversion']:
            continue

        if row['status'] == 'missing':
            deducted = Decimal('0')
        else:
            converted_required = convert_quantity(required, row['required_unit'], item.unit)
            if converted_required is None:
                continue
            deducted = min(available, converted_required)

        if deducted <= 0:
            continue

        item.quantity = max(Decimal('0'), available - deducted)
        item.save(update_fields=['quantity', 'updated_at'])
        updated_items.append(item)

    return updated_items

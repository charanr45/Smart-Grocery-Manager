from decimal import Decimal
from math import asin, cos, radians, sin, sqrt

from django.conf import settings
from django.db import transaction
from django.utils import timezone

from .models import CustomerProfile, GroceryItem, MarketplaceOrder, MarketplaceOrderItem, Product, Purchase, Shop, ShopItem, ShoppingListItem
from .recipe_logic import canonicalize_name, convert_quantity, normalize_unit


def haversine_km(latitude_a, longitude_a, latitude_b, longitude_b):
    radius = 6371.0088
    latitude_delta = radians(float(latitude_b) - float(latitude_a))
    longitude_delta = radians(float(longitude_b) - float(longitude_a))
    value = sin(latitude_delta / 2) ** 2 + cos(radians(float(latitude_a))) * cos(radians(float(latitude_b))) * sin(longitude_delta / 2) ** 2
    return radius * 2 * asin(sqrt(value))


def nearby_shops(profile):
    if not profile or profile.latitude is None or profile.longitude is None:
        return []
    results = []
    for shop in Shop.objects.filter(active=True).exclude(latitude__isnull=True).exclude(longitude__isnull=True):
        shop.distance_km = haversine_km(profile.latitude, profile.longitude, shop.latitude, shop.longitude)
        radius_km = getattr(settings, 'SHOP_SEARCH_RADIUS_KM', getattr(settings, 'MARKETPLACE_RADIUS_KM', 5))
        if shop.distance_km <= radius_km:
            results.append(shop)
    return sorted(results, key=lambda shop: shop.distance_km)


def _matching_items(shop, requested_items):
    result = []
    for requested in requested_items:
        item = None
        product = requested.product or Product.resolve_by_name(requested.item_name)
        candidates = ShopItem.objects.filter(shop=shop, product=product) if product else ShopItem.objects.filter(shop=shop, product_name__iexact=requested.item_name)
        for candidate in candidates:
            if normalize_unit(candidate.unit) == normalize_unit(requested.unit) or convert_quantity(Decimal('1'), requested.unit, candidate.unit) is not None:
                item = candidate
                break
        result.append((requested, item))
    return result


def _quantity_in_shop_unit(quantity, requested_unit, shop_unit):
    if normalize_unit(requested_unit) == normalize_unit(shop_unit):
        return quantity
    converted = convert_quantity(quantity, requested_unit, shop_unit)
    if converted is None:
        raise ValueError('Compatible unit configuration required.')
    return converted


def _compute_quantities_for_shop_item(line, shop_item):
    if shop_item is None:
        return Decimal('0'), Decimal('0'), 'unavailable'
    requested_quantity = _quantity_in_shop_unit(line.quantity, line.unit, shop_item.unit)
    available_quantity = shop_item.available_quantity
    if not shop_item.is_available or available_quantity <= 0:
        confirmed = Decimal('0')
        remaining = requested_quantity
        status = 'unavailable'
    elif available_quantity >= requested_quantity:
        confirmed = requested_quantity
        remaining = Decimal('0')
        status = 'available'
    else:
        confirmed = available_quantity
        remaining = requested_quantity - available_quantity
        status = 'partially_available'
    return confirmed, remaining, status


def create_marketplace_order(customer, shop, shopping_items):
    shopping_items = list(shopping_items)
    if not shopping_items or any(item.user_id != customer.id or item.status != 'pending' for item in shopping_items):
        raise ValueError('Only your pending shopping-list items can be ordered.')
    with transaction.atomic():
        if MarketplaceOrder.objects.filter(customer=customer, shop=shop, status__in=['pending', 'processing', 'waiting_confirmation', 'confirmed', 'ready', 'partially_available', 'unavailable']).exists():
            raise ValueError('An active order for these items already exists.')
        order = MarketplaceOrder.objects.create(customer=customer, shop=shop)
        subtotal = Decimal('0')
        discount = Decimal('0')
        for requested, shop_item in _matching_items(shop, shopping_items):
            if shop_item is None:
                raise ValueError(f'{requested.item_name} is not sold by this shop in {requested.unit}.')
            final_price = shop_item.final_unit_price
            line_total = requested.quantity * final_price
            subtotal += requested.quantity * shop_item.price
            discount += requested.quantity * (shop_item.price - final_price)
            product = requested.product or shop_item.product or Product.resolve_by_name(shop_item.product_name)
            MarketplaceOrderItem.objects.create(
                order=order, shop_item=shop_item, product=product, product_name=product.name if product else shop_item.product_name,
                quantity=requested.quantity, confirmed_quantity=Decimal('0'), remaining_quantity=requested.quantity,
                unit=requested.unit, original_price=shop_item.price,
                discount=shop_item.price - final_price, final_unit_price=final_price,
                total_price=line_total, availability_status='requested', status='requested',
            )
        order.subtotal = subtotal
        order.discount = discount
        order.total = subtotal - discount
        order.save(update_fields=['subtotal', 'discount', 'total', 'updated_at'])
        return order


def process_marketplace_order(order):
    with transaction.atomic():
        order = MarketplaceOrder.objects.select_for_update().get(pk=order.pk)
        if order.status != 'pending':
            raise ValueError('Order has already been processed.')
        has_partial_or_unavailable = False
        for line in order.items.select_related('shop_item'):
            if line.shop_item is None:
                line.confirmed_quantity = Decimal('0')
                line.remaining_quantity = line.quantity
                line.availability_status = 'unavailable'
                line.status = 'unavailable'
                line.save(update_fields=['confirmed_quantity', 'remaining_quantity', 'availability_status', 'status'])
                has_partial_or_unavailable = True
                continue
            item = ShopItem.objects.select_for_update().filter(pk=line.shop_item_id, shop=order.shop).first()
            if item is None:
                line.confirmed_quantity = Decimal('0')
                line.remaining_quantity = line.quantity
                line.availability_status = 'unavailable'
                line.status = 'unavailable'
                line.save(update_fields=['confirmed_quantity', 'remaining_quantity', 'availability_status', 'status'])
                has_partial_or_unavailable = True
                continue
            confirmed, remaining, status_value = _compute_quantities_for_shop_item(line, item)
            line.confirmed_quantity = confirmed
            line.remaining_quantity = remaining
            line.availability_status = status_value
            line.status = status_value
            line.save(update_fields=['confirmed_quantity', 'remaining_quantity', 'availability_status', 'status'])
            if confirmed < line.quantity:
                has_partial_or_unavailable = True
        if has_partial_or_unavailable:
            order.status = 'waiting_confirmation'
        else:
            order.status = 'confirmed'
        order.save(update_fields=['status', 'updated_at'])
        return order


def accept_partial_order(order):
    with transaction.atomic():
        order = MarketplaceOrder.objects.select_for_update().get(pk=order.pk)
        if order.status not in {'waiting_confirmation', 'partially_available', 'unavailable'}:
            raise ValueError('This order is not waiting for confirmation.')
        order.items.select_for_update()
        available = list(order.items.filter(availability_status__in=['available', 'partially_available']))
        if not available:
            order.status = 'waiting_confirmation'
            order.save(update_fields=['status', 'updated_at'])
            return order
        for line in available:
            if line.confirmed_quantity < 0:
                raise ValueError(f'{line.product_name} has an invalid confirmed quantity.')
            if line.remaining_quantity < 0:
                raise ValueError(f'{line.product_name} has an invalid remaining quantity.')

        available_ids = [line.pk for line in available]
        order.items.exclude(pk__in=available_ids).delete()

        order.status = 'confirmed'
        order.subtotal = sum((line.confirmed_quantity * line.final_unit_price) for line in available)
        order.discount = sum((line.confirmed_quantity * line.discount) for line in available)
        order.total = order.subtotal - order.discount
        order.save(update_fields=['subtotal', 'discount', 'total', 'status', 'updated_at'])
        return order


def _find_matching_shopping_list_item(user, product_name, unit=None):
    queryset = ShoppingListItem.objects.filter(user=user, status='pending').order_by('created_at', 'id')
    product = Product.resolve_by_name(product_name)
    if product:
        product_item = queryset.filter(product=product).first()
        if product_item is not None:
            return product_item
    product_key = canonicalize_name(product_name)
    for item in queryset:
        if canonicalize_name(item.item_name) == product_key:
            if unit is None or normalize_unit(item.unit) == normalize_unit(unit):
                return item
    for item in queryset:
        if canonicalize_name(item.item_name) in {product_key, product_key[:-1] if product_key.endswith('s') else product_key + 's'}:
            if unit is None or normalize_unit(item.unit) == normalize_unit(unit):
                return item
    return None


def _update_shopping_list_from_order_line(customer, line):
    remaining_quantity = max(Decimal('0'), line.quantity - line.confirmed_quantity)
    shopping_item = _find_matching_shopping_list_item(customer, line.product_name, line.unit)

    if shopping_item is None:
        if remaining_quantity > 0:
            ShoppingListItem.objects.create(
                user=customer,
                product=line.product,
                item_name=line.product.name if line.product else line.product_name,
                quantity=remaining_quantity,
                unit=line.unit,
                status='pending',
            )
        return

    if remaining_quantity > 0:
        adjusted_quantity = remaining_quantity
        if normalize_unit(shopping_item.unit) != normalize_unit(line.unit):
            converted = convert_quantity(remaining_quantity, line.unit, shopping_item.unit)
            if converted is not None:
                adjusted_quantity = converted
        shopping_item.quantity = adjusted_quantity
        shopping_item.unit = shopping_item.unit or line.unit
        shopping_item.status = 'pending'
        shopping_item.save(update_fields=['quantity', 'unit', 'status', 'updated_at'])
    else:
        shopping_item.delete()


def complete_marketplace_order(order):
    with transaction.atomic():
        order = MarketplaceOrder.objects.select_for_update().get(pk=order.pk)
        if order.status == 'completed':
            return order
        if order.status not in {'confirmed', 'ready'}:
            raise ValueError('Only confirmed orders can be completed.')

        for line in order.items.select_for_update().all():
            if line.confirmed_quantity <= 0:
                _update_shopping_list_from_order_line(order.customer, line)
                line.status = 'completed' if line.confirmed_quantity > 0 else 'unavailable'
                line.availability_status = 'available' if line.confirmed_quantity > 0 else 'unavailable'
                line.save(update_fields=['status', 'availability_status'])
                continue

            shop_item = ShopItem.objects.select_for_update().filter(pk=line.shop_item_id, shop=order.shop).first()
            if shop_item is None:
                raise ValueError(f'{line.product_name} is no longer available in the shop inventory.')
            quantity_for_update = _quantity_in_shop_unit(line.confirmed_quantity, line.unit, shop_item.unit)
            if shop_item.available_quantity < quantity_for_update:
                raise ValueError('Some confirmed items are no longer available in the required quantity.')
            if normalize_unit(shop_item.unit) != normalize_unit(line.unit):
                quantity_for_update = _quantity_in_shop_unit(line.confirmed_quantity, line.unit, shop_item.unit)
            shop_item.available_quantity -= quantity_for_update
            shop_item.save(update_fields=['available_quantity', 'updated_at'])

            product = line.product or Product.resolve_by_name(line.product_name)
            item = GroceryItem.objects.filter(user=order.customer, product=product).first() if product else None
            if item is None:
                item = GroceryItem.objects.filter(
                    user=order.customer,
                    name__iexact=product.name if product else line.product_name,
                ).first()
            quantity = line.confirmed_quantity
            if item is None:
                item = GroceryItem.objects.create(user=order.customer, product=product, name=product.name if product else line.product_name, quantity=0, unit=product.canonical_unit if product else line.unit, minimum_stock=0, stock_step=1, current_price=line.final_unit_price)
            else:
                if normalize_unit(item.unit) != normalize_unit(line.unit):
                    converted = convert_quantity(quantity, line.unit, item.unit)
                    if converted is None:
                        raise ValueError(f'Unit mismatch for {line.product_name}.')
                    quantity = converted
            item.quantity += quantity
            item.save(update_fields=['quantity', 'updated_at'])
            Purchase.objects.create(user=order.customer, product=product or item.product, grocery_item=item, quantity=quantity, price=line.final_unit_price, purchase_date=timezone.now().date(), store_name=order.shop.name)
            _update_shopping_list_from_order_line(order.customer, line)
            line.status = 'completed'
            line.availability_status = 'available'
            line.save(update_fields=['status', 'availability_status'])

        order.status = 'completed'
        order.completed_at = timezone.now()
        order.inventory_applied_at = order.completed_at
        order.save(update_fields=['status', 'completed_at', 'inventory_applied_at', 'updated_at'])
        return order

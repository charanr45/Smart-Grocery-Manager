from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from django.db.models import Q, Sum, Count, F
from django.db import DatabaseError, models, transaction
from django.utils import timezone
from django.views.decorators.csrf import csrf_protect
from django.views.decorators.http import require_http_methods
from datetime import timedelta
from decimal import Decimal
import json
import os
import logging
from functools import wraps

from .models import GroceryItem, Product, Purchase, ShoppingListItem, OrderGroup, OrderGroupItem, Collection, CollectionItem, Recipe, RecipeIngredient, Shop, OrderContact, CustomerProfile, ShopItem, MarketplaceOrder
from .forms import (
    UserRegisterForm, GroceryItemForm, PurchaseForm,
    ShoppingListItemForm, SearchForm, ExpenseFilterForm, CollectionForm, CollectionItemForm, OrderContactForm, LocationForm, ShopItemForm
)
from .recipe_logic import build_recipe_inventory_summary, add_missing_recipe_items_to_shopping_list, cook_recipe, normalize_unit, scale_quantity, convert_quantity
from .contact_services import build_order_message, normalize_phone_number, is_valid_phone_number, build_whatsapp_deep_link, whatsapp_is_configured, sms_is_configured, send_whatsapp_message, send_sms_message
from .marketplace_services import nearby_shops, create_marketplace_order, process_marketplace_order, accept_partial_order, complete_marketplace_order
from .shop_seed import seed_shop_items

logger = logging.getLogger(__name__)


def shop_owner_required(view):
    @wraps(view)
    @login_required(login_url='shop_owner_login')
    def wrapped(request, *args, **kwargs):
        if not Shop.objects.filter(owner=request.user, active=True).exists():
            messages.error(request, 'Shopkeeper access is required.')
            return redirect('dashboard')
        return view(request, *args, **kwargs)
    return wrapped


def sync_shopping_list_for_user(user):
    """Keep pending and in-stock shopping rows aligned with inventory."""
    rows = ShoppingListItem.objects.filter(
        user=user,
        grocery_item__isnull=False,
        status__in=['pending', 'in_stock'],
    ).select_related('grocery_item')
    for row in rows:
        item = row.grocery_item
        if item.product and row.product_id != item.product_id:
            row.product = item.product
            row.item_name = item.product.name
            row.unit = item.product.canonical_unit
            row.save(update_fields=['product', 'item_name', 'unit', 'updated_at'])
        if item.is_item_in_stock() and row.status != 'in_stock':
            row.status = 'in_stock'
            row.save(update_fields=['status', 'updated_at'])
        elif not item.is_item_in_stock() and row.status == 'in_stock':
            row.status = 'pending'
            row.quantity = max(item.get_ideal_stock() - item.quantity, 0)
            row.save(update_fields=['status', 'quantity', 'updated_at'])

    low_items = GroceryItem.objects.filter(user=user, quantity__lt=F('minimum_stock'))
    for item in low_items:
        active_row = ShoppingListItem.objects.filter(
            user=user,
            status__in=['pending', 'in_stock'],
        ).filter(Q(grocery_item=item) | Q(item_name__iexact=item.name)).first()
        if active_row is None:
            ShoppingListItem.objects.create(
                user=user,
                grocery_item=item,
                item_name=item.name,
                quantity=max(item.get_ideal_stock() - item.quantity, 0),
                unit=item.unit,
            )


def adjust_inventory_stock_view(request, pk):
    """Adjust stock by one configured Decimal step and synchronize buying rows."""
    if request.method != 'POST':
        return JsonResponse({'success': False, 'error_type': 'METHOD_NOT_ALLOWED', 'message': 'Use POST to adjust stock.'}, status=405)

    item = get_object_or_404(GroceryItem, pk=pk, user=request.user)
    direction = request.POST.get('direction')
    if direction not in {'increase', 'decrease'}:
        return JsonResponse({'success': False, 'error_type': 'INVALID_DIRECTION', 'message': 'Invalid stock adjustment.'}, status=400)

    with transaction.atomic():
        item = GroceryItem.objects.select_for_update().get(pk=pk, user=request.user)
        step = item.stock_step
        if step <= 0:
            return JsonResponse({'success': False, 'error_type': 'INVALID_STOCK_STEP', 'message': 'Invalid quantity step for this item.'}, status=400)
        if direction == 'increase':
            item.quantity += step
        else:
            item.quantity = max(Decimal('0'), item.quantity - step)
        item.save(update_fields=['quantity', 'updated_at'])
        sync_shopping_list_for_user(request.user)

    payload = {
        'success': True,
        'message': 'Stock increased successfully.' if direction == 'increase' else 'Stock decreased successfully.',
        'current_stock': str(item.quantity),
        'stock_status': item.get_stock_status(),
        'total_value': str(item.get_total_value()),
    }
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse(payload)
    messages.success(request, payload['message'])
    return redirect('inventory')


# Authentication Views
def register_view(request):
    """User registration view"""
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, 'Account created successfully! Please log in.')
            return redirect('login')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = UserRegisterForm()

    return render(request, 'grocery/auth/register.html', {'form': form})


def login_view(request):
    """User login view"""
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome back, {user.username}!')
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid username or password.')

    return render(request, 'grocery/auth/login.html')


def logout_view(request):
    """User logout view"""
    logout(request)
    messages.success(request, 'Logged out successfully!')
    return redirect('login')


# Dashboard View
@login_required(login_url='login')
def dashboard_view(request):
    """Dashboard view with statistics"""
    user = request.user
    if Shop.objects.filter(owner=user, active=True).exists():
        return redirect('shop_owner_dashboard')
    sync_shopping_list_for_user(user)
    today = timezone.now().date()
    month_start = today.replace(day=1)

    # Get statistics
    total_items = GroceryItem.objects.filter(user=user).count()
    low_stock_items = GroceryItem.objects.filter(user=user, quantity__lt=F('minimum_stock'))
    all_inventory_items = GroceryItem.objects.filter(user=user)
    stock_counts = {
        'low': sum(item.get_stock_status() == 'low' for item in all_inventory_items),
        'medium': sum(item.get_stock_status() == 'medium' for item in all_inventory_items),
        'full': sum(item.get_stock_status() == 'full' for item in all_inventory_items),
    }
    low_stock_count = stock_counts['low']
    shopping_list_count = ShoppingListItem.objects.filter(user=user, status='pending').count()

    # Calculate monthly expense
    monthly_purchases = Purchase.objects.filter(
        user=user,
        purchase_date__gte=month_start
    )
    monthly_expense = monthly_purchases.aggregate(
        total=Sum(F('quantity') * F('price'), output_field=models.DecimalField())
    )['total'] or Decimal('0.00')

    # Recent purchases
    recent_purchases = Purchase.objects.filter(user=user).order_by('-purchase_date')[:5]

    # Low stock items (for quick add to shopping list)
    low_stock_list = low_stock_items.order_by('-updated_at')[:5]

    # Last 30 days expense trend
    daily_expenses = {}
    for i in range(30):
        date = today - timedelta(days=i)
        day_expense = Purchase.objects.filter(
            user=user,
            purchase_date=date
        ).aggregate(
            total=Sum(F('quantity') * F('price'), output_field=models.DecimalField())
        )['total'] or Decimal('0.00')
        daily_expenses[date.strftime('%d-%b')] = float(day_expense)

    context = {
        'total_items': total_items,
        'low_stock_count': low_stock_count,
        'stock_counts': stock_counts,
        'shopping_list_count': shopping_list_count,
        'monthly_expense': monthly_expense,
        'recent_purchases': recent_purchases,
        'low_stock_items': low_stock_list,
        'daily_expenses': json.dumps(daily_expenses),
    }

    return render(request, 'grocery/dashboard.html', context)


# Grocery Inventory Views
@login_required(login_url='login')
def inventory_view(request):
    """Inventory list view"""
    user = request.user
    items = GroceryItem.objects.filter(user=user)

    # Search functionality
    search_query = request.GET.get('search', '')
    if search_query:
        items = items.filter(name__icontains=search_query)

    # Sort
    sort_by = request.GET.get('sort', '-updated_at')
    if sort_by in ['name', '-name', 'quantity', '-quantity', 'current_price', '-current_price', '-updated_at']:
        items = items.order_by(sort_by)

    status_filter = request.GET.get('status', '')
    if status_filter in ['low', 'medium', 'full']:
        filtered_ids = [item.pk for item in items if item.get_stock_status() == status_filter]
        items = items.filter(pk__in=filtered_ids)

    today = timezone.now().date()
    expiring_soon_items = items.filter(
        expiry_date__isnull=False,
        expiry_date__gte=today,
        expiry_date__lte=today + timedelta(days=7),
    ).order_by('expiry_date')[:5]

    low_stock_items = items.filter(quantity__lt=F('minimum_stock'))
    healthy_stock_items = items.filter(quantity__gte=F('minimum_stock'))

    context = {
        'items': items,
        'low_stock_items': low_stock_items,
        'healthy_stock_items': healthy_stock_items,
        'today': today,
        'expiring_soon_items': expiring_soon_items,
        'search_query': search_query,
        'sort_by': sort_by,
        'status_filter': status_filter,
        'stock_counts': {
            'all': GroceryItem.objects.filter(user=user).count(),
            'low': sum(item.get_stock_status() == 'low' for item in GroceryItem.objects.filter(user=user)),
            'medium': sum(item.get_stock_status() == 'medium' for item in GroceryItem.objects.filter(user=user)),
            'full': sum(item.get_stock_status() == 'full' for item in GroceryItem.objects.filter(user=user)),
        },
    }

    return render(request, 'grocery/inventory.html', context)


@login_required(login_url='login')
def recipe_assistant_view(request):
    """Recipe catalog page with name search and sorting."""
    recipes = Recipe.objects.all().prefetch_related('ingredients')
    search_query = request.GET.get('q', '').strip()
    if search_query:
        recipes = recipes.filter(name__icontains=search_query)

    regions = sorted({recipe.region for recipe in Recipe.objects.all() if recipe.region})
    context = {
        'recipes': recipes,
        'search_query': search_query,
        'regions': regions,
    }
    return render(request, 'grocery/recipes.html', context)


@login_required(login_url='login')
def recipe_detail_view(request, pk):
    """Detailed recipe page with inventory comparison and serving controls."""
    recipe = get_object_or_404(Recipe.objects.prefetch_related('ingredients'), pk=pk)
    servings = request.GET.get('servings', recipe.default_servings)
    try:
        servings = int(servings)
    except (TypeError, ValueError):
        servings = recipe.default_servings
    if servings <= 0:
        servings = recipe.default_servings

    statuses = build_recipe_inventory_summary(request.user, recipe, servings)
    context = {
        'recipe': recipe,
        'servings': servings,
        'ingredients': statuses,
        'status_message': 'Recipe inventory is available for this serving count.' if statuses else 'No ingredients found for this recipe.',
    }
    return render(request, 'grocery/recipe_detail.html', context)


@login_required(login_url='login')
def recipe_status_json_view(request, pk):
    """AJAX endpoint returning the live inventory comparison for a recipe on a chosen serving count."""
    recipe = get_object_or_404(Recipe, pk=pk)
    servings = request.GET.get('servings', recipe.default_servings)
    try:
        servings = int(servings)
    except (TypeError, ValueError):
        servings = recipe.default_servings
    if servings <= 0:
        servings = recipe.default_servings

    ingredients = build_recipe_inventory_summary(request.user, recipe, servings)
    return JsonResponse({'success': True, 'ingredients': [
        {
            'ingredient_name': row['ingredient_name'],
            'required_quantity': str(row['required_quantity']),
            'required_unit': row['required_unit'],
            'available_quantity': str(row['available_quantity']),
            'available_unit': row['available_unit'],
            'missing_quantity': str(row['missing_quantity']) if row['missing_quantity'] is not None else None,
            'missing_unit': row['missing_unit'],
            'inventory_name': row['inventory_name'],
            'status': row['status'],
        }
        for row in ingredients
    ]})


@login_required(login_url='login')
def recipe_action_json_view(request, pk):
    """AJAX endpoint for adding missing ingredients or deducting cooked ingredients from inventory."""
    recipe = get_object_or_404(Recipe, pk=pk)
    if request.method != 'POST':
        return JsonResponse({'success': False, 'error': 'POST request required.'}, status=405)

    try:
        payload = json.loads(request.body.decode('utf-8'))
    except (TypeError, ValueError):
        return JsonResponse({'success': False, 'error': 'Invalid request payload.'}, status=400)

    action = payload.get('action')
    servings = payload.get('servings', recipe.default_servings)
    try:
        servings = int(servings)
    except (TypeError, ValueError):
        return JsonResponse({'success': False, 'error': 'Invalid serving quantity.'}, status=400)
    if servings <= 0:
        return JsonResponse({'success': False, 'error': 'Invalid quantity.'}, status=400)

    try:
        if action == 'add_missing':
            result = add_missing_recipe_items_to_shopping_list(request.user, recipe, servings)
            sync_shopping_list_for_user(request.user)
            return JsonResponse({
                'success': True,
                'message': f"Added {len(result.get('created', [])) + len(result.get('updated', []))} missing item(s) to the shopping list.",
            })

        if action == 'cook':
            updated = cook_recipe(request.user, recipe, servings)
            sync_shopping_list_for_user(request.user)
            if not updated:
                return JsonResponse({'success': False, 'error': 'Ingredient is not available in inventory.'}, status=400)
            return JsonResponse({'success': True, 'message': f"Inventory updated for {recipe.name}."})

        return JsonResponse({'success': False, 'error': 'Invalid action.'}, status=400)
    except Exception:
        return JsonResponse({'success': False, 'error': 'Unable to update inventory.'}, status=400)


@login_required(login_url='login')
def add_grocery_view(request):
    """Add new grocery item"""
    if request.method == 'POST':
        form = GroceryItemForm(request.POST)
        if form.is_valid():
            item = form.save(commit=False)
            item.user = request.user
            item.save()
            sync_shopping_list_for_user(request.user)
            messages.success(request, 'Grocery item added successfully!')
            return redirect('inventory')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = GroceryItemForm()

    context = {'form': form}
    return render(request, 'grocery/add_grocery.html', context)


@login_required(login_url='login')
def edit_grocery_view(request, pk):
    """Edit grocery item"""
    item = get_object_or_404(GroceryItem, pk=pk, user=request.user)

    if request.method == 'POST':
        form = GroceryItemForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            sync_shopping_list_for_user(request.user)
            messages.success(request, 'Grocery item updated successfully!')
            return redirect('inventory')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = GroceryItemForm(instance=item)

    context = {'form': form, 'item': item}
    return render(request, 'grocery/edit_grocery.html', context)


@login_required(login_url='login')
def delete_grocery_view(request, pk):
    """Delete grocery item"""
    item = get_object_or_404(GroceryItem, pk=pk, user=request.user)

    if request.method == 'POST':
        item.delete()
        messages.success(request, 'Grocery item deleted successfully!')
        return redirect('inventory')

    context = {'item': item}
    return render(request, 'grocery/delete_grocery.html', context)


# Shopping List Views
@login_required(login_url='login')
def shopping_list_view(request):
    """Shopping list view"""
    user = request.user
    sync_shopping_list_for_user(user)
    items = ShoppingListItem.objects.filter(user=user)

    # Search functionality
    search_query = request.GET.get('search', '')
    if search_query:
        items = items.filter(item_name__icontains=search_query)

    # Filter by status
    status_filter = request.GET.get('status', '')
    if status_filter:
        items = items.filter(status=status_filter)

    pending_count = ShoppingListItem.objects.filter(user=user, status='pending').count()
    purchased_count = ShoppingListItem.objects.filter(user=user, status='purchased').count()
    items_to_buy = items.filter(status='pending').order_by('created_at', 'id')
    purchased_items = items.filter(status='purchased')

    context = {
        'items': items,
        'search_query': search_query,
        'status_filter': status_filter,
        'pending_count': pending_count,
        'purchased_count': purchased_count,
        'items_to_buy': items_to_buy,
        'purchased_items': purchased_items,
    }

    return render(request, 'grocery/shopping_list.html', context)


@login_required(login_url='login')
def add_shopping_item_to_inventory_view(request, pk):
    """Create an inventory record for a custom pending shopping item."""
    item = get_object_or_404(ShoppingListItem, pk=pk, user=request.user)

    if request.method != 'POST':
        return redirect('shopping_list')

    if item.grocery_item or item.status != 'pending':
        messages.info(request, f'{item.item_name} is already linked to inventory.')
        return redirect('shopping_list')

    product = item.product or Product.resolve_by_name(item.item_name)
    grocery_item, _ = GroceryItem.objects.get_or_create(
        user=request.user,
        product=product,
        name=product.name if product else item.item_name,
        defaults={
            'quantity': 0,
            'unit': product.canonical_unit if product else item.unit,
            'minimum_stock': item.quantity,
            'current_price': 0,
        },
    )
    item.grocery_item = grocery_item
    item.product = grocery_item.product or product
    item.item_name = item.product.name if item.product else item.item_name
    item.unit = item.product.canonical_unit if item.product else item.unit
    item.save(update_fields=['grocery_item', 'product', 'item_name', 'unit', 'updated_at'])
    messages.success(request, f'{item.item_name} was added to inventory.')
    return redirect('inventory')


@login_required(login_url='login')
def add_to_shopping_list_view(request):
    """Add item to shopping list"""
    if request.method == 'POST':
        form = ShoppingListItemForm(request.POST, user=request.user)
        if form.is_valid():
            item = form.save(commit=False)
            item.user = request.user
            item.product = item.product or (item.grocery_item.product if item.grocery_item else Product.resolve_by_name(item.item_name))
            if item.product:
                item.item_name = item.product.name
                item.unit = item.product.canonical_unit
            if item.grocery_item and not item.item_name:
                item.item_name = item.grocery_item.name

            # Check for duplicates
            existing = ShoppingListItem.objects.filter(
                user=request.user,
                status__in=['pending', 'in_stock']
            ).filter(
                Q(product=item.product) |
                Q(item_name__iexact=item.item_name) |
                Q(grocery_item=item.grocery_item)
            ).first()

            if item.grocery_item and item.grocery_item.is_item_in_stock() and existing is None:
                item.status = 'in_stock'
                item.save()
                messages.info(request, f'{item.item_name} is already sufficiently available in inventory.')
                return redirect('shopping_list')
            if existing:
                messages.warning(request, 'This item is already in your shopping list!')
            else:
                item.save()
                messages.success(request, 'Item added to shopping list!')
                return redirect('shopping_list')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = ShoppingListItemForm(user=request.user)

    context = {'form': form}
    return render(request, 'grocery/add_shopping_item.html', context)


@login_required(login_url='login')
def edit_shopping_item_view(request, pk):
    """Edit a user's shopping item while parsing quantity and unit together."""
    item = get_object_or_404(ShoppingListItem, pk=pk, user=request.user)
    form = ShoppingListItemForm(request.POST or None, instance=item, user=request.user)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Shopping list item updated.')
        return redirect('shopping_list')
    return render(request, 'grocery/edit_shopping_item.html', {'form': form, 'item': item})


@login_required(login_url='login')
def update_shopping_item_status_view(request, pk):
    """Update shopping list item status"""
    item = get_object_or_404(ShoppingListItem, pk=pk, user=request.user)

    if request.method == 'POST':
        requested_action = request.POST.get('action')
        with transaction.atomic():
            item = ShoppingListItem.objects.select_for_update().get(pk=pk, user=request.user)
            if item.status == 'pending':
                if requested_action == 'undo':
                    messages.error(request, 'This item has not been purchased yet.')
                    return redirect('shopping_list')
                grocery_item = item.grocery_item
                if grocery_item is None:
                    product = item.product or Product.resolve_by_name(item.item_name)
                    grocery_item, _ = GroceryItem.objects.get_or_create(
                        user=request.user,
                        product=product,
                        name=product.name if product else item.item_name,
                        defaults={
                            'quantity': 0,
                            'unit': product.canonical_unit if product else item.unit,
                            'minimum_stock': 0,
                            'current_price': 0,
                        },
                    )
                    item.grocery_item = grocery_item
                    item.product = grocery_item.product or product

                Purchase.objects.create(
                    user=request.user,
                    product=item.product or grocery_item.product,
                    grocery_item=grocery_item,
                    quantity=item.quantity,
                    price=grocery_item.current_price,
                    store_name='Shopping list',
                    source_shopping_item=item,
                )
                grocery_item.quantity += item.quantity
                grocery_item.save(update_fields=['quantity', 'updated_at'])
                item.status = 'purchased'
                item.save(update_fields=['status', 'grocery_item', 'updated_at'])
                messages.success(request, f'{item.item_name} moved to Purchases and inventory updated.')
            elif item.status == 'in_stock':
                messages.info(request, f'{item.item_name} is already in stock and does not need to be purchased.')
            elif requested_action == 'purchase':
                messages.error(request, 'This item has already been purchased.')
            else:
                generated_purchase = getattr(item, 'generated_purchase', None)
                if generated_purchase:
                    grocery_item = generated_purchase.grocery_item
                    grocery_item.quantity -= generated_purchase.quantity
                    grocery_item.save(update_fields=['quantity', 'updated_at'])
                    generated_purchase.delete()
                item.status = 'pending'
                item.save(update_fields=['status', 'updated_at'])
                messages.info(request, f'{item.item_name} returned to pending items.')

    return redirect('shopping_list')


@login_required(login_url='login')
def delete_shopping_item_view(request, pk):
    """Delete exactly one owned shopping-list row without touching related data."""
    if request.method == 'POST':
        try:
            with transaction.atomic():
                item = ShoppingListItem.objects.select_for_update().filter(
                    pk=pk,
                    user=request.user,
                ).first()
                if item is None:
                    messages.info(request, 'Shopping list item was already deleted or was not found.')
                    return redirect('shopping_list')
                item.delete()
            messages.success(request, 'Item removed from your shopping list.')
        except DatabaseError:
            logger.exception('Unable to delete shopping-list item %s for user %s', pk, request.user.pk)
            messages.error(request, 'Unable to delete the item. Please try again.')
        return redirect('shopping_list')

    item = ShoppingListItem.objects.filter(pk=pk, user=request.user).first()
    if item is None:
        messages.info(request, 'Shopping list item was already deleted or was not found.')
        return redirect('shopping_list')
    return render(request, 'grocery/delete_shopping_item.html', {'item': item})


@login_required(login_url='login')
def clear_completed_shopping_list_view(request):
    """Clear completed shopping list items"""
    if request.method == 'POST':
        count = ShoppingListItem.objects.filter(user=request.user, status='purchased').delete()[0]
        messages.success(request, f'{count} purchased items removed!')
        return redirect('shopping_list')

    context = {
        'count': ShoppingListItem.objects.filter(user=request.user, status='purchased').count()
    }
    return render(request, 'grocery/clear_shopping_list.html', context)


@login_required(login_url='login')
def add_low_stock_to_shopping_view(request, pk):
    """Add a user-entered quantity for a low-stock Product to the shopping list."""
    item = get_object_or_404(GroceryItem, pk=pk, user=request.user)

    if request.method != 'POST':
        messages.error(request, 'Use the add-to-list action to add this item.')
        return redirect('inventory')

    if item.is_item_in_stock():
        messages.info(request, f'{item.name} is already in stock.')
        return redirect('inventory')

    try:
        required_quantity = Decimal(request.POST.get('required_quantity', ''))
    except (TypeError, ArithmeticError):
        messages.error(request, 'Enter the quantity you want to add to the shopping list.')
        return redirect('inventory')
    if required_quantity <= 0:
        messages.error(request, 'Shopping-list quantity must be greater than zero.')
        return redirect('inventory')

    product = item.product or Product.resolve_by_name(item.name)

    # Check if already in shopping list
    existing = ShoppingListItem.objects.filter(
        user=request.user,
        status__in=['pending', 'in_stock'],
    ).filter(Q(product=product) | Q(grocery_item=item) | Q(item_name__iexact=item.name)).first()

    if existing:
        if existing.quantity != required_quantity:
            existing.quantity = required_quantity
            existing.product = product or existing.product
            existing.item_name = product.name if product else existing.item_name
            existing.unit = product.canonical_unit if product else existing.unit
            existing.save(update_fields=['quantity', 'product', 'item_name', 'unit', 'updated_at'])
            messages.success(request, 'Shopping-list quantity updated.')
        else:
            messages.warning(request, 'This item is already in your shopping list!')
    else:
        ShoppingListItem.objects.create(
            user=request.user,
            product=product,
            grocery_item=item,
            item_name=product.name if product else item.name,
            quantity=required_quantity,
            unit=product.canonical_unit if product else item.unit,
        )
        messages.success(request, 'Item added to shopping list!')

    return redirect('inventory')


@login_required(login_url='login')
def create_order_group_view(request):
    """Create an order group automatically from all current shopping-list items."""
    if request.method != 'POST':
        messages.error(request, 'Use POST to create an order group.')
        return redirect('shopping_list')

    shopping_items = ShoppingListItem.objects.filter(
        user=request.user,
        status='pending',
    ).order_by('created_at', 'id')

    if not shopping_items.exists():
        messages.error(request, 'No items available in the Shopping List to create an order.')
        return redirect('shopping_list')

    existing_group = OrderGroup.objects.filter(user=request.user, status='open').prefetch_related('items').filter(
        items__shopping_list_item__in=shopping_items
    ).annotate(item_count=Count('items')).filter(item_count=shopping_items.count()).first()
    if existing_group is not None:
        messages.info(request, f'An open order group already exists for these items: {existing_group.group_name}.')
        return redirect('order')

    with transaction.atomic():
        order_number = OrderGroup.objects.filter(user=request.user).count() + 1
        order_group = OrderGroup.objects.create(
            user=request.user,
            group_name=f'Order #{order_number}',
            status='open',
        )
        for item in shopping_items:
            OrderGroupItem.objects.create(
                order_group=order_group,
                shopping_list_item=item,
                product=item.product,
                grocery_item=item.grocery_item,
                item_name=item.item_name,
                quantity=item.quantity,
                unit=item.unit,
            )
        shopping_items.delete()

    messages.success(request, f'Order group "{order_group.group_name}" was created successfully.')
    return redirect('order')


@login_required(login_url='login')
def order_view(request):
    """Display legacy order groups and local marketplace orders for the user."""
    order_groups = OrderGroup.objects.filter(user=request.user).prefetch_related('items')
    marketplace_orders = MarketplaceOrder.objects.filter(customer=request.user).prefetch_related('items', 'shop')
    context = {'order_groups': order_groups, 'marketplace_orders': marketplace_orders}
    return render(request, 'grocery/order.html', context)


@login_required(login_url='login')
def order_detail_view(request, pk):
    """Display the complete details of a single order group."""
    order_group = get_object_or_404(OrderGroup.objects.filter(user=request.user).prefetch_related('items'), pk=pk)
    context = {'order_group': order_group}
    return render(request, 'grocery/order_detail.html', context)


@login_required(login_url='login')
def order_update_view(request, pk):
    """Update an existing order group name and item quantities."""
    order_group = get_object_or_404(OrderGroup.objects.filter(user=request.user).prefetch_related('items'), pk=pk)

    if request.method == 'POST':
        group_name = (request.POST.get('group_name') or '').strip()
        if not group_name:
            messages.error(request, 'Please enter a valid group name.')
            return redirect('order_update', pk=order_group.pk)

        add_item_ids = request.POST.getlist('add_items')
        if add_item_ids:
            for item_id in add_item_ids:
                item = get_object_or_404(ShoppingListItem, pk=item_id, user=request.user)
                existing = order_group.items.filter(item_name__iexact=item.item_name, shopping_list_item=item).exists()
                if existing:
                    continue
                OrderGroupItem.objects.create(
                    order_group=order_group,
                    shopping_list_item=item,
                    grocery_item=item.grocery_item,
                    item_name=item.item_name,
                    quantity=item.quantity,
                    unit=item.unit,
                )

        for order_item in order_group.items.all():
            delete_flag = request.POST.get(f'remove_{order_item.pk}')
            if delete_flag == 'on':
                order_item.delete()
                continue

            quantity_value = request.POST.get(f'quantity_{order_item.pk}')
            if quantity_value is None or quantity_value == '':
                messages.error(request, f'Please enter a valid quantity for {order_item.item_name}.')
                return redirect('order_update', pk=order_group.pk)
            try:
                quantity = Decimal(str(quantity_value))
            except Exception:
                messages.error(request, 'Please enter a valid quantity.')
                return redirect('order_update', pk=order_group.pk)
            if quantity <= 0:
                messages.error(request, 'Please enter a valid quantity.')
                return redirect('order_update', pk=order_group.pk)
            order_item.quantity = quantity
            order_item.save(update_fields=['quantity', 'updated_at'])

        order_group.group_name = group_name
        order_group.save(update_fields=['group_name', 'updated_at'])
        messages.success(request, 'Order group updated successfully.')
        return redirect('order')

    available_items = ShoppingListItem.objects.filter(user=request.user, status__in=['pending', 'in_stock']).exclude(
        id__in=order_group.items.values_list('shopping_list_item_id', flat=True)
    )
    context = {'order_group': order_group, 'available_items': available_items}
    return render(request, 'grocery/order_update.html', context)


@login_required(login_url='login')
def order_bought_view(request, pk):
    """Mark an order group as bought and synchronize inventory and shopping list."""
    order_group = get_object_or_404(OrderGroup, pk=pk, user=request.user)

    if order_group.status == 'bought':
        messages.error(request, 'This order has already been marked as bought.')
        return redirect('order')

    if request.method != 'POST':
        messages.error(request, 'Use POST to mark the order as bought.')
        return redirect('order')

    with transaction.atomic():
        order_group = OrderGroup.objects.select_for_update().get(pk=pk, user=request.user)
        if order_group.status == 'bought':
            messages.error(request, 'This order has already been marked as bought.')
            return redirect('order')

        missing_items = []
        for order_item in order_group.items.select_related('grocery_item', 'shopping_list_item').all():
            inventory_item = order_item.grocery_item
            if inventory_item is None:
                inventory_item = GroceryItem.objects.filter(user=request.user, name__iexact=order_item.item_name).first()
            if inventory_item is None:
                missing_items.append(order_item)
                continue

            requested_quantity = Decimal(str(order_item.quantity))
            inventory_unit = normalize_unit(inventory_item.unit)
            matched_unit = normalize_unit(order_item.unit)
            processed_quantity = requested_quantity
            if inventory_unit != matched_unit:
                converted = convert_quantity(requested_quantity, order_item.unit, inventory_item.unit)
                if converted is None:
                    messages.error(request, f'The item unit is not compatible with the inventory unit for {order_item.item_name}.')
                    return redirect('order')
                processed_quantity = converted

            inventory_item.quantity += processed_quantity
            inventory_item.save(update_fields=['quantity', 'updated_at'])

            if order_item.shopping_list_item_id:
                ShoppingListItem.objects.filter(pk=order_item.shopping_list_item_id, user=request.user).delete()
            else:
                ShoppingListItem.objects.filter(
                    user=request.user,
                    status__in=['pending', 'in_stock'],
                    item_name__iexact=order_item.item_name,
                ).delete()

        if missing_items:
            order_group.status = 'open'
            order_group.save(update_fields=['status', 'updated_at'])
            messages.warning(request, f'{missing_items[0].item_name} is not currently in Inventory.')
            return redirect('order_missing_inventory', pk=order_group.pk, item_pk=missing_items[0].pk)

        order_group.status = 'bought'
        order_group.save(update_fields=['status', 'updated_at'])

    messages.success(request, f'Order group "{order_group.group_name}" was marked as bought and inventory was updated.')
    return redirect('order')


@login_required(login_url='login')
def order_missing_inventory_view(request, pk, item_pk):
    """Allow the user to create a missing inventory item when an order item does not exist in stock."""
    order_group = get_object_or_404(OrderGroup, pk=pk, user=request.user)
    order_item = get_object_or_404(OrderGroupItem, pk=item_pk, order_group=order_group)

    if request.method == 'POST':
        name = (request.POST.get('name') or '').strip()
        quantity = request.POST.get('quantity')
        unit = (request.POST.get('unit') or '').strip()
        minimum_stock = request.POST.get('minimum_stock')
        maximum_stock = request.POST.get('maximum_stock') or None

        if not name:
            messages.error(request, 'Please enter a valid item name.')
            return render(request, 'grocery/order_missing_inventory.html', {'order_group': order_group, 'order_item': order_item})

        try:
            item_quantity = Decimal(str(quantity)) if quantity not in (None, '') else Decimal('0')
            minimum_value = Decimal(str(minimum_stock)) if minimum_stock not in (None, '') else Decimal('0')
            maximum_value = Decimal(str(maximum_stock)) if maximum_stock not in (None, '') else None
        except Exception:
            messages.error(request, 'Please enter valid numeric stock values.')
            return render(request, 'grocery/order_missing_inventory.html', {'order_group': order_group, 'order_item': order_item})

        if item_quantity < 0 or minimum_value < 0:
            messages.error(request, 'Quantity and minimum stock cannot be negative.')
            return render(request, 'grocery/order_missing_inventory.html', {'order_group': order_group, 'order_item': order_item})

        with transaction.atomic():
            grocery_item, _ = GroceryItem.objects.get_or_create(
                user=request.user,
                name=name,
                defaults={
                    'quantity': item_quantity,
                    'unit': unit or order_item.unit,
                    'minimum_stock': minimum_value,
                    'maximum_stock': maximum_value,
                    'stock_step': Decimal('1'),
                    'current_price': Decimal('0'),
                },
            )
            if grocery_item.quantity != item_quantity:
                grocery_item.quantity = item_quantity
                grocery_item.unit = unit or order_item.unit
                grocery_item.minimum_stock = minimum_value
                grocery_item.maximum_stock = maximum_value
                grocery_item.save(update_fields=['quantity', 'unit', 'minimum_stock', 'maximum_stock', 'updated_at'])

            order_item.grocery_item = grocery_item
            order_item.save(update_fields=['grocery_item', 'updated_at'])

            remaining_missing = OrderGroupItem.objects.filter(order_group=order_group, grocery_item__isnull=True).first()
            if remaining_missing is None:
                order_group.status = 'bought'
                order_group.save(update_fields=['status', 'updated_at'])
                messages.success(request, f'Order group "{order_group.group_name}" was marked as bought and inventory was updated.')
                return redirect('order')

            messages.success(request, f'{name} was added to inventory. Please complete the remaining missing items.')
            return redirect('order_missing_inventory', pk=order_group.pk, item_pk=remaining_missing.pk)

    return render(request, 'grocery/order_missing_inventory.html', {'order_group': order_group, 'order_item': order_item})


@login_required(login_url='login')
def order_delete_view(request, pk):
    """Delete an entire order and its item records without modifying inventory."""
    order_group = get_object_or_404(OrderGroup, pk=pk, user=request.user)

    if request.method == 'POST':
        with transaction.atomic():
            order_group.delete()
        messages.success(request, 'Order deleted successfully.')
        return redirect('order')

    return render(request, 'grocery/order_delete.html', {'order_group': order_group})


def shop_owner_register_view(request):
    """Register a shop owner and create their shop record."""
    if request.user.is_authenticated:
        return redirect('shop_owner_dashboard')

    if request.method == 'POST':
        username = (request.POST.get('username') or '').strip()
        email = (request.POST.get('email') or '').strip()
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')
        shop_name = (request.POST.get('shop_name') or '').strip()
        phone_number = (request.POST.get('phone_number') or '').strip()
        city = (request.POST.get('city') or '').strip()
        shop_address = (request.POST.get('shop_address') or '').strip()
        latitude = request.POST.get('latitude')
        longitude = request.POST.get('longitude')

        if not all([username, email, password1, password2, shop_name]):
            messages.error(request, 'Please complete all required fields.')
            return render(request, 'grocery/shop_owner_register.html')
        if password1 != password2:
            messages.error(request, 'Passwords do not match.')
            return render(request, 'grocery/shop_owner_register.html')
        if User.objects.filter(username=username).exists():
            messages.error(request, 'That username is already in use.')
            return render(request, 'grocery/shop_owner_register.html')
        if User.objects.filter(email=email).exists():
            messages.error(request, 'That email is already in use.')
            return render(request, 'grocery/shop_owner_register.html')
        if phone_number and not is_valid_phone_number(phone_number):
            messages.error(request, 'Please enter a valid phone number.')
            return render(request, 'grocery/shop_owner_register.html')

        try:
            latitude_value = Decimal(latitude) if latitude not in ('', None) else None
            longitude_value = Decimal(longitude) if longitude not in ('', None) else None
        except Exception:
            messages.error(request, 'Please enter valid latitude and longitude values.')
            return render(request, 'grocery/shop_owner_register.html')
        if latitude_value is None or longitude_value is None or not (-90 <= latitude_value <= 90) or not (-180 <= longitude_value <= 180):
            messages.error(request, 'Shop latitude must be between -90 and 90 and longitude between -180 and 180.')
            return render(request, 'grocery/shop_owner_register.html')

        with transaction.atomic():
            user = User.objects.create_user(username=username, email=email, password=password1)
            shop = Shop.objects.create(
                owner=user,
                name=shop_name,
                phone_number=normalize_phone_number(phone_number) if phone_number else '',
                city=city,
                address=shop_address,
                latitude=latitude_value,
                longitude=longitude_value,
            )
            seed_shop_items(shop)
        login(request, user)
        messages.success(request, f'Shop owner account created for {shop.name}.')
        return redirect('shop_owner_dashboard')

    return render(request, 'grocery/shop_owner_register.html')


def shop_owner_login_view(request):
    """Login as a shop owner."""
    if request.user.is_authenticated:
        return redirect('shop_owner_dashboard')

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, 'Logged in as shop owner.')
            return redirect('shop_owner_dashboard')
        messages.error(request, 'Invalid username or password.')

    return render(request, 'grocery/shop_owner_login.html')


@shop_owner_required
def shop_owner_dashboard_view(request):
    """Display the owner dashboard with products and orders sent to their shop."""
    shop = Shop.objects.filter(owner=request.user).first()
    if shop:
        seed_shop_items(shop)
    marketplace_orders = MarketplaceOrder.objects.filter(shop=shop) if shop else MarketplaceOrder.objects.none()
    context = {
        'shop': shop,
        'shop_items': shop.items.all() if shop else ShopItem.objects.none(),
        'order_requests': OrderContact.objects.filter(shop=shop).select_related('order', 'customer').order_by('-created_at') if shop else OrderContact.objects.none(),
        'pending_orders': marketplace_orders.filter(status='pending').count(),
        'processing_orders': marketplace_orders.filter(status__in=['processing', 'waiting_confirmation']).count(),
        'completed_orders': marketplace_orders.filter(status='completed').count(),
        'recent_orders': marketplace_orders.prefetch_related('items').order_by('-created_at')[:5],
    }
    return render(request, 'grocery/shop_owner_dashboard.html', context)


@shop_owner_required
def shop_owner_profile_view(request):
    """Display the shop profile for the authenticated shop owner."""
    shop = Shop.objects.filter(owner=request.user).first()
    return render(request, 'grocery/shop_owner_profile.html', {'shop': shop})


@shop_owner_required
def shop_owner_orders_view(request):
    """List the orders sent to the shop owner."""
    shop = Shop.objects.filter(owner=request.user).first()
    order_requests = OrderContact.objects.filter(shop=shop).select_related('order').order_by('-created_at') if shop else []
    return render(request, 'grocery/shop_owner_orders.html', {'shop': shop, 'order_requests': order_requests})


@shop_owner_required
def shop_owner_products_view(request):
    """Placeholder products page for shop owners."""
    shop = Shop.objects.filter(owner=request.user).first()
    return render(request, 'grocery/shop_owner_products.html', {'shop': shop, 'products': []})


@csrf_protect
@require_http_methods(['POST'])
def whatsapp_webhook_view(request):
    """A minimal WhatsApp delivery-status webhook endpoint using a shared secret."""
    secret = request.headers.get('X-Webhook-Secret') or request.META.get('HTTP_X_WEBHOOK_SECRET')
    expected = os.getenv('WHATSAPP_WEBHOOK_SECRET', '')
    if expected and secret != expected:
        return JsonResponse({'status': 'unauthorized'}, status=401)

    try:
        payload = json.loads(request.body.decode('utf-8') or '{}')
    except Exception:
        return JsonResponse({'status': 'invalid'}, status=400)

    message_id = payload.get('id') or payload.get('provider_message_id')
    status = str(payload.get('status') or '').lower()
    if not message_id or not status:
        return JsonResponse({'status': 'invalid'}, status=400)

    if status not in {'ready', 'sent', 'delivered', 'read', 'failed', 'opened'}:
        return JsonResponse({'status': 'unsupported'}, status=400)

    OrderContact.objects.filter(provider_message_id=message_id).update(status=status, updated_at=timezone.now())
    return JsonResponse({'status': 'ok'})


@login_required(login_url='login')
def order_contact_view(request, pk):
    """Allow a customer to send an order message to a shop using a validated destination phone number."""
    order_group = get_object_or_404(OrderGroup, pk=pk, user=request.user)
    if request.method == 'POST':
        form = OrderContactForm(request.POST)
        if form.is_valid():
            phone_number = form.cleaned_data['phone_number']
            contact_method = request.POST.get('contact_method', 'whatsapp').strip().lower()
            if contact_method not in {'whatsapp', 'sms'}:
                contact_method = 'whatsapp'
            message = build_order_message(order_group)

            if contact_method == 'whatsapp' and not whatsapp_is_configured():
                whatsapp_url = build_whatsapp_deep_link(phone_number, message)
                return redirect(whatsapp_url)

            if contact_method == 'sms' and not sms_is_configured():
                messages.error(request, 'SMS service is not configured.')
                return render(request, 'grocery/order_detail.html', {'order_group': order_group, 'contact_form': form})

            if contact_method == 'whatsapp':
                result = send_whatsapp_message(phone_number, message)
            else:
                result = send_sms_message(phone_number, message)

            order_contact = order_group.communications.create(
                customer=request.user,
                phone_number=phone_number,
                contact_method=contact_method,
                message=message,
                status='opened' if contact_method == 'whatsapp' and not whatsapp_is_configured() else result.get('status', 'ready'),
                provider_message_id=result.get('provider_message_id'),
            )
            if result.get('success'):
                messages.success(request, result.get('message', 'Order message was sent.'))
            else:
                messages.error(request, result.get('message', 'Message could not be sent.'))
            return redirect('order_detail', pk=order_group.pk)
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, error)
    else:
        initial_phone = getattr(order_group, 'customer_phone_number', None) or ''
        form = OrderContactForm(initial={'phone_number': initial_phone, 'contact_method': 'whatsapp'})

    return render(request, 'grocery/order_detail.html', {'order_group': order_group, 'contact_form': form, 'contact_section': True})


@login_required(login_url='login')
def order_contact_whatsapp_view(request, pk):
    """Open WhatsApp deep link as a user-facing communication action."""
    order_group = get_object_or_404(OrderGroup, pk=pk, user=request.user)
    form = OrderContactForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        phone_number = form.cleaned_data['phone_number']
        message = build_order_message(order_group)
        url = build_whatsapp_deep_link(phone_number, message)
        if not url:
            messages.error(request, 'Please enter a valid phone number.')
            return redirect('order_detail', pk=order_group.pk)

        order_group.communications.create(
            customer=request.user,
            phone_number=phone_number,
            contact_method='whatsapp',
            message=message,
            status='opened',
        )
        messages.info(request, 'WhatsApp chat opened.')
        return redirect(url)

    messages.error(request, 'Please enter a valid phone number.')
    return redirect('order_detail', pk=order_group.pk)


@login_required(login_url='login')
def order_contact_sms_view(request, pk):
    """Send order by SMS through the configured provider if enabled."""
    order_group = get_object_or_404(OrderGroup, pk=pk, user=request.user)
    form = OrderContactForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        phone_number = form.cleaned_data['phone_number']
        message = build_order_message(order_group)
        result = send_sms_message(phone_number, message)
        order_group.communications.create(
            customer=request.user,
            phone_number=phone_number,
            contact_method='sms',
            message=message,
            status=result.get('status', 'failed'),
            provider_message_id=result.get('provider_message_id'),
        )
        if result.get('success'):
            messages.success(request, result.get('message', 'SMS message sent.'))
        else:
            messages.error(request, result.get('message', 'SMS could not be sent. Please try again.'))
        return redirect('order_detail', pk=order_group.pk)

    messages.error(request, 'Please enter a valid phone number.')
    return redirect('order_detail', pk=order_group.pk)


# Purchase Views
@login_required(login_url='login')
def purchases_view(request):
    """Purchase history view"""
    user = request.user
    purchases = Purchase.objects.filter(user=user)

    # Search functionality
    search_query = request.GET.get('search', '')
    if search_query:
        purchases = purchases.filter(
            Q(grocery_item__name__icontains=search_query) |
            Q(store_name__icontains=search_query)
        )

    # Filter by date
    date_filter = request.GET.get('date_from', '')
    if date_filter:
        purchases = purchases.filter(purchase_date__gte=date_filter)

    purchases = purchases.order_by('-purchase_date')
    context = {
        'purchases': purchases,
        'search_query': search_query,
        'date_filter': date_filter,
    }

    return render(request, 'grocery/purchases.html', context)


@login_required(login_url='login')
def add_purchase_view(request):
    """Add new purchase"""
    form = PurchaseForm()
    form.fields['grocery_item'].queryset = GroceryItem.objects.filter(user=request.user)
    if request.method == 'POST':
        form = PurchaseForm(request.POST)
        form.fields['grocery_item'].queryset = GroceryItem.objects.filter(user=request.user)
        if form.is_valid():
            purchase = form.save(commit=False)
            purchase.user = request.user
            with transaction.atomic():
                purchase.save()
                item = purchase.grocery_item
                item.quantity += purchase.quantity
                item.current_price = purchase.price
                item.save()
                sync_shopping_list_for_user(request.user)

            messages.success(request, 'Purchase recorded and inventory updated!')
            return redirect('purchases')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    

    context = {'form': form}
    return render(request, 'grocery/add_purchase.html', context)


@login_required(login_url='login')
def edit_purchase_view(request, pk):
    """Edit purchase"""
    purchase = get_object_or_404(Purchase, pk=pk, user=request.user)
    original_item = purchase.grocery_item
    old_quantity = purchase.quantity

    form = PurchaseForm(instance=purchase)
    form.fields['grocery_item'].queryset = GroceryItem.objects.filter(user=request.user)
    if request.method == 'POST':
        form = PurchaseForm(request.POST, instance=purchase)
        form.fields['grocery_item'].queryset = GroceryItem.objects.filter(user=request.user)
        if form.is_valid():
            with transaction.atomic():
                purchase = form.save()
                if original_item == purchase.grocery_item:
                    item = purchase.grocery_item
                    item.quantity += purchase.quantity - old_quantity
                    item.current_price = purchase.price
                    item.save()
                else:
                    original_item.quantity -= old_quantity
                    original_item.save()
                    item = purchase.grocery_item
                    item.quantity += purchase.quantity
                    item.current_price = purchase.price
                    item.save()
                sync_shopping_list_for_user(request.user)

            messages.success(request, 'Purchase updated and inventory adjusted!')
            return redirect('purchases')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    context = {'form': form, 'purchase': purchase}
    return render(request, 'grocery/edit_purchase.html', context)


@login_required(login_url='login')
def delete_purchase_view(request, pk):
    """Delete purchase"""
    purchase = get_object_or_404(Purchase, pk=pk, user=request.user)

    if request.method == 'POST':
        with transaction.atomic():
            item = purchase.grocery_item
            item.quantity -= purchase.quantity
            item.save()
            purchase.delete()
            sync_shopping_list_for_user(request.user)
        messages.success(request, 'Purchase deleted and inventory adjusted!')
        return redirect('purchases')

    context = {'purchase': purchase}
    return render(request, 'grocery/delete_purchase.html', context)


# Expense Views
@login_required(login_url='login')
def expenses_view(request):
    """Expense tracking view"""
    user = request.user
    today = timezone.now().date()
    month_start = today.replace(day=1)

    # Get all purchases for current month
    purchases = Purchase.objects.filter(user=user, purchase_date__gte=month_start)

    # Filter by month/year
    month_filter = request.GET.get('month', '')
    year_filter = request.GET.get('year', '')

    if month_filter and year_filter:
        try:
            year = int(year_filter)
            month = int(month_filter)
            first_day = today.replace(year=year, month=month, day=1)
            if month == 12:
                last_day = first_day.replace(year=year + 1, month=1, day=1) - timedelta(days=1)
            else:
                last_day = first_day.replace(month=month + 1, day=1) - timedelta(days=1)
            purchases = Purchase.objects.filter(user=user, purchase_date__range=[first_day, last_day])
        except (ValueError, TypeError):
            pass

    purchases = purchases.order_by('-purchase_date')

    # Calculate totals
    total_spending = purchases.aggregate(
        total=Sum(F('quantity') * F('price'), output_field=models.DecimalField())
    )['total'] or Decimal('0.00')

    # Previous month spending
    if month_start.month == 1:
        prev_month_start = today.replace(year=today.year - 1, month=12, day=1)
    else:
        prev_month_start = today.replace(month=today.month - 1, day=1)
    prev_month_end = month_start - timedelta(days=1)

    prev_month_spending = Purchase.objects.filter(
        user=user,
        purchase_date__range=[prev_month_start, prev_month_end]
    ).aggregate(
        total=Sum(F('quantity') * F('price'), output_field=models.DecimalField())
    )['total'] or Decimal('0.00')

    context = {
        'purchases': purchases,
        'total_spending': total_spending,
        'prev_month_spending': prev_month_spending,
        'month_filter': month_filter,
        'year_filter': year_filter,
    }

    return render(request, 'grocery/expenses.html', context)


# Price History View
@login_required(login_url='login')
def price_history_view(request):
    """Price history view"""
    user = request.user
    items = GroceryItem.objects.filter(user=user)

    # Get price history for each item
    item_price_history = []
    for item in items:
        purchases = item.purchases.all().order_by('-purchase_date')
        if purchases.exists():
            price_changes = []
            for i, purchase in enumerate(purchases):
                if i > 0:
                    prev_price = purchases[i - 1].price
                    price_diff = purchase.price - prev_price
                    status = 'increased' if price_diff > 0 else 'decreased' if price_diff < 0 else 'no change'
                    price_changes.append({
                        'purchase': purchase,
                        'previous_price': prev_price,
                        'price_diff': abs(price_diff),
                        'status': status,
                    })
            if price_changes:
                item_price_history.append({
                    'item': item,
                    'price_changes': price_changes
                })

    context = {'item_price_history': item_price_history}
    return render(request, 'grocery/price_history.html', context)


# Reports View
@login_required(login_url='login')
def reports_view(request):
    """Reports view"""
    user = request.user
    today = timezone.now().date()

    # Get month and year for report
    month_filter = request.GET.get('month', today.month)
    year_filter = request.GET.get('year', today.year)

    try:
        month = int(month_filter)
        year = int(year_filter)
    except (ValueError, TypeError):
        month = today.month
        year = today.year

    # Date range for the selected month
    first_day = today.replace(year=year, month=month, day=1)
    if month == 12:
        last_day = first_day.replace(year=year + 1, month=1, day=1) - timedelta(days=1)
    else:
        last_day = first_day.replace(month=month + 1, day=1) - timedelta(days=1)

    purchases = Purchase.objects.filter(
        user=user,
        purchase_date__range=[first_day, last_day]
    )

    # Report data
    total_spending = purchases.aggregate(
        total=Sum(F('quantity') * F('price'), output_field=models.DecimalField())
    )['total'] or Decimal('0.00')

    # Most purchased items
    most_purchased = purchases.values('grocery_item__name').annotate(
        total_qty=Sum('quantity'),
        total_price=Sum(F('quantity') * F('price'), output_field=models.DecimalField())
    ).order_by('-total_qty')[:5]

    # Low stock items
    low_stock = GroceryItem.objects.filter(user=user, quantity__lte=F('minimum_stock'))

    # Total inventory items
    total_items = GroceryItem.objects.filter(user=user).count()
    average_item_price = GroceryItem.objects.filter(user=user).aggregate(
        average=models.Avg('current_price')
    )['average'] or Decimal('0.00')

    context = {
        'month': month,
        'year': year,
        'total_spending': total_spending,
        'most_purchased': most_purchased,
        'low_stock': low_stock,
        'total_items': total_items,
        'average_item_price': average_item_price,
        'recent_purchases': purchases.order_by('-purchase_date')[:10],
    }

    return render(request, 'grocery/reports.html', context)


# Collection Views
@login_required(login_url='login')
def collections_view(request):
    """List the user's reusable shopping collections and add new items."""
    user_collections = Collection.objects.filter(user=request.user).prefetch_related('items')
    context = {
        'collections': user_collections,
        'collection_form': CollectionForm(),
        'item_form': CollectionItemForm(),
    }
    return render(request, 'grocery/collections.html', context)


@login_required(login_url='login')
def add_collection_view(request):
    """Create a collection and optionally add its first item."""
    if request.method != 'POST':
        return redirect('collections')

    collection_form = CollectionForm(request.POST)
    item_form = CollectionItemForm(request.POST)
    if collection_form.is_valid() and item_form.is_valid():
        collection = collection_form.save(commit=False)
        collection.user = request.user
        collection.save()
        item = item_form.save(commit=False)
        item.collection = collection
        item.save()
        messages.success(request, 'Collection created with its first item.')
        return redirect('collections')

    messages.error(request, 'Please correct the collection and item details.')
    return render(request, 'grocery/collections.html', {
        'collections': Collection.objects.filter(user=request.user).prefetch_related('items'),
        'collection_form': collection_form,
        'item_form': item_form,
    })

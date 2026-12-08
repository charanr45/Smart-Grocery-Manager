from django.contrib import messages
from functools import wraps
from django.contrib.auth.decorators import login_required
from django.conf import settings
from django.shortcuts import get_object_or_404, redirect, render
from django.db import transaction

from .forms import LocationForm, ShopItemForm, ShopProfileForm
from .models import CustomerProfile, MarketplaceOrder, Shop, ShopItem, ShoppingListItem
from .marketplace_services import nearby_shops, create_marketplace_order, process_marketplace_order, accept_partial_order, complete_marketplace_order
from .shop_seed import seed_shop_items


def shopkeeper_required(view):
    @wraps(view)
    @login_required(login_url='shop_owner_login')
    def wrapped(request, *args, **kwargs):
        if not Shop.objects.filter(owner=request.user, active=True).exists():
            messages.error(request, 'Shopkeeper access is required.')
            return redirect('dashboard')
        return view(request, *args, **kwargs)
    return wrapped


def _profile(user):
    profile, _ = CustomerProfile.objects.get_or_create(user=user)
    return profile


@login_required(login_url='login')
def customer_location_view(request):
    profile = _profile(request.user)
    form = LocationForm(request.POST or None, initial={'latitude': profile.latitude, 'longitude': profile.longitude, 'address': profile.address})
    if request.method == 'POST' and form.is_valid():
        for field, value in form.cleaned_data.items():
            setattr(profile, field, value)
        profile.save()
        messages.success(request, 'Location saved.')
        return redirect('nearby_shops')
    return render(request, 'grocery/customer_location.html', {'form': form, 'profile': profile})


@login_required(login_url='login')
def nearby_shops_view(request):
    profile = _profile(request.user)
    shops = nearby_shops(profile)
    radius_km = getattr(settings, 'SHOP_SEARCH_RADIUS_KM', getattr(settings, 'MARKETPLACE_RADIUS_KM', 5))
    return render(request, 'grocery/nearby_shops.html', {'shops': shops, 'radius_km': radius_km, 'has_location': profile.latitude is not None})


@login_required(login_url='login')
def send_marketplace_order_view(request, shop_id):
    profile = _profile(request.user)
    if profile.latitude is None:
        messages.error(request, 'Please set your location before sending an order.')
        return redirect('customer_location')
    shop = get_object_or_404(Shop, pk=shop_id, active=True)
    if shop not in nearby_shops(profile):
        messages.error(request, 'That shop is outside the delivery radius.')
        return redirect('nearby_shops')
    shopping_items = list(ShoppingListItem.objects.filter(user=request.user, status='pending').order_by('created_at', 'id'))
    if not shopping_items:
        messages.error(request, 'Your shopping list has no pending items.')
        return redirect('shopping_list')
    if request.method == 'POST':
        try:
            order = create_marketplace_order(request.user, shop, shopping_items)
        except ValueError as error:
            messages.error(request, str(error))
            return redirect('send_marketplace_order', shop_id=shop.pk)
        messages.success(request, 'Order sent to the shopkeeper.')
        return redirect('marketplace_order_detail', pk=order.pk)
    shop_items = shop.items.filter(is_available=True, available_quantity__gt=0)
    return render(request, 'grocery/order_preview.html', {'shop': shop, 'items': shopping_items, 'shop_items': shop_items})


@login_required(login_url='login')
def marketplace_orders_view(request):
    orders = MarketplaceOrder.objects.filter(customer=request.user).prefetch_related('items', 'shop')
    return render(request, 'grocery/marketplace_orders.html', {'orders': orders})


@login_required(login_url='login')
def marketplace_order_detail_view(request, pk):
    order = get_object_or_404(MarketplaceOrder.objects.prefetch_related('items'), pk=pk, customer=request.user)
    return render(request, 'grocery/marketplace_order_detail.html', {'order': order})


@login_required(login_url='login')
def marketplace_order_action_view(request, pk, action):
    order = get_object_or_404(MarketplaceOrder, pk=pk, customer=request.user)
    if request.method != 'POST':
        return redirect('marketplace_order_detail', pk=pk)
    try:
        if action == 'accept':
            accept_partial_order(order)
        elif action == 'reject':
            order.status = 'cancelled'
            order.save(update_fields=['status', 'updated_at'])
        else:
            raise ValueError('Invalid order action.')
        messages.success(request, 'Order updated.')
    except ValueError as error:
        messages.error(request, str(error))
    return redirect('marketplace_order_detail', pk=pk)


@shopkeeper_required
def shop_inventory_view(request):
    shop = get_object_or_404(Shop, owner=request.user, active=True)
    seed_shop_items(shop)
    return render(request, 'grocery/shop_inventory.html', {'shop': shop, 'items': shop.items.all()})


@shopkeeper_required
def shop_profile_edit_view(request):
    shop = get_object_or_404(Shop, owner=request.user, active=True)
    form = ShopProfileForm(request.POST or None, instance=shop)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Shop profile and location saved.')
        return redirect('shop_profile_edit')
    return render(request, 'grocery/shop_profile_edit.html', {'shop': shop, 'form': form})


@shopkeeper_required
def shop_item_edit_view(request, pk=None):
    shop = get_object_or_404(Shop, owner=request.user, active=True)
    item = get_object_or_404(ShopItem, pk=pk, shop=shop) if pk else None
    form = ShopItemForm(request.POST or None, instance=item)
    if request.method == 'POST' and form.is_valid():
        product = form.save(commit=False)
        product.shop = shop
        product.save()
        return redirect('shop_inventory')
    return render(request, 'grocery/shop_item_form.html', {'form': form, 'item': item})


@shopkeeper_required
def shop_orders_view(request):
    shop = get_object_or_404(Shop, owner=request.user, active=True)
    orders = MarketplaceOrder.objects.filter(shop=shop).prefetch_related('items').order_by('-created_at')
    return render(request, 'grocery/shop_marketplace_orders.html', {'orders': orders, 'shop': shop})


@shopkeeper_required
def shop_order_action_view(request, pk, action):
    order = get_object_or_404(MarketplaceOrder, pk=pk, shop__owner=request.user, shop__active=True)
    if request.method == 'POST':
        try:
            if action == 'process':
                process_marketplace_order(order)
            elif action == 'complete':
                complete_marketplace_order(order)
            elif action == 'cancelled' and order.status in {'pending', 'confirmed'}:
                order.status = 'cancelled'
                order.save(update_fields=['status', 'updated_at'])
            elif action == 'ready' and order.status == 'confirmed':
                order.status = action
                order.save(update_fields=['status', 'updated_at'])
            else:
                raise ValueError('Invalid order transition.')
            messages.success(request, 'Order updated.')
        except ValueError as error:
            messages.error(request, str(error))
    return redirect('shop_marketplace_orders')

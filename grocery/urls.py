from django.urls import path
from . import views
from . import marketplace_views

urlpatterns = [
    # Auth URLs
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    # Dashboard
    path('', views.dashboard_view, name='dashboard'),

    # Inventory URLs
    path('inventory/', views.inventory_view, name='inventory'),
    path('inventory/add/', views.add_grocery_view, name='add_grocery'),
    path('inventory/<int:pk>/edit/', views.edit_grocery_view, name='edit_grocery'),
    path('inventory/<int:pk>/delete/', views.delete_grocery_view, name='delete_grocery'),
    path('inventory/<int:pk>/adjust-stock/', views.adjust_inventory_stock_view, name='adjust_inventory_stock'),

    # Shopping List URLs
    path('shopping-list/', views.shopping_list_view, name='shopping_list'),
    path('shopping-list/add/', views.add_to_shopping_list_view, name='add_shopping_item'),
    path('shopping-list/<int:pk>/edit/', views.edit_shopping_item_view, name='edit_shopping_item'),
    path('shopping-list/<int:pk>/add-to-inventory/', views.add_shopping_item_to_inventory_view, name='add_shopping_item_to_inventory'),
    path('shopping-list/<int:pk>/status/', views.update_shopping_item_status_view, name='update_shopping_status'),
    path('shopping-list/<int:pk>/delete/', views.delete_shopping_item_view, name='delete_shopping_item'),
    path('shopping-list/clear-completed/', views.clear_completed_shopping_list_view, name='clear_shopping_list'),
    path('location/', marketplace_views.customer_location_view, name='customer_location'),
    path('shops/', marketplace_views.nearby_shops_view, name='nearby_shops'),
    path('shops/<int:shop_id>/order/', marketplace_views.send_marketplace_order_view, name='send_marketplace_order'),
    path('marketplace/orders/', marketplace_views.marketplace_orders_view, name='marketplace_orders'),
    path('marketplace/orders/<int:pk>/', marketplace_views.marketplace_order_detail_view, name='marketplace_order_detail'),
    path('marketplace/orders/<int:pk>/<str:action>/', marketplace_views.marketplace_order_action_view, name='marketplace_order_action'),
    path('shopping-list/create-order-group/', views.create_order_group_view, name='create_order_group'),
    path('dashboard/add-low-stock/<int:pk>/', views.add_low_stock_to_shopping_view, name='add_low_stock_to_list'),

    # Order URLs
    path('order/', views.order_view, name='order'),
    path('order/<int:pk>/', views.order_detail_view, name='order_detail'),
    path('order/<int:pk>/update/', views.order_update_view, name='order_update'),
    path('order/<int:pk>/delete/', views.order_delete_view, name='order_delete'),
    path('order/<int:pk>/missing/<int:item_pk>/', views.order_missing_inventory_view, name='order_missing_inventory'),
    path('order/<int:pk>/bought/', views.order_bought_view, name='order_bought'),
    path('order/<int:pk>/contact/', views.order_contact_view, name='order_contact'),
    path('order/<int:pk>/contact/whatsapp/', views.order_contact_whatsapp_view, name='order_contact_whatsapp'),
    path('order/<int:pk>/contact/sms/', views.order_contact_sms_view, name='order_contact_sms'),

    # Shop Owner URLs
    path('shop-owner/register/', views.shop_owner_register_view, name='shop_owner_register'),
    path('shop-owner/login/', views.shop_owner_login_view, name='shop_owner_login'),
    path('shop-owner/dashboard/', views.shop_owner_dashboard_view, name='shop_owner_dashboard'),
    path('shop-owner/profile/', views.shop_owner_profile_view, name='shop_owner_profile'),
    path('shop-owner/profile/edit/', marketplace_views.shop_profile_edit_view, name='shop_profile_edit'),
    path('shop-owner/orders/', views.shop_owner_orders_view, name='shop_owner_orders'),
    path('shop-owner/products/', views.shop_owner_products_view, name='shop_owner_products'),
    path('shop-owner/inventory/', marketplace_views.shop_inventory_view, name='shop_inventory'),
    path('shop-owner/inventory/add/', marketplace_views.shop_item_edit_view, name='shop_item_add'),
    path('shop-owner/inventory/<int:pk>/edit/', marketplace_views.shop_item_edit_view, name='shop_item_edit'),
    path('shop-owner/marketplace-orders/', marketplace_views.shop_orders_view, name='shop_marketplace_orders'),
    path('shop-owner/marketplace-orders/<int:pk>/<str:action>/', marketplace_views.shop_order_action_view, name='shop_marketplace_order_action'),
    path('shopkeeper/items/', marketplace_views.shop_inventory_view, name='shopkeeper_items'),
    path('shopkeeper/items/add/', marketplace_views.shop_item_edit_view, name='shopkeeper_item_add'),
    path('shopkeeper/items/<int:pk>/edit/', marketplace_views.shop_item_edit_view, name='shopkeeper_item_edit'),
    path('shopkeeper/location/', marketplace_views.shop_profile_edit_view, name='shopkeeper_location'),
    path('shopkeeper/orders/', marketplace_views.shop_orders_view, name='shopkeeper_orders'),

    # Webhooks
    path('webhooks/whatsapp/', views.whatsapp_webhook_view, name='whatsapp_webhook'),

    # Purchase URLs
    path('purchases/', views.purchases_view, name='purchases'),
    path('purchases/add/', views.add_purchase_view, name='add_purchase'),
    path('purchases/<int:pk>/edit/', views.edit_purchase_view, name='edit_purchase'),
    path('purchases/<int:pk>/delete/', views.delete_purchase_view, name='delete_purchase'),

    # Recipe / Dish Assistant URLs
    path('recipes/', views.recipe_assistant_view, name='recipes'),
    path('recipes/<int:pk>/', views.recipe_detail_view, name='recipe_detail'),
    path('recipes/<int:pk>/status/', views.recipe_status_json_view, name='recipe_status_json'),
    path('recipes/<int:pk>/action/', views.recipe_action_json_view, name='recipe_action_json'),

    # Expense URLs
    path('expenses/', views.expenses_view, name='expenses'),

    # Price History URLs
    path('price-history/', views.price_history_view, name='price_history'),

    # Reports URLs
    path('reports/', views.reports_view, name='reports'),

    # Collection URLs
    path('collections/', views.collections_view, name='collections'),
    path('collections/add/', views.add_collection_view, name='add_collection'),
]

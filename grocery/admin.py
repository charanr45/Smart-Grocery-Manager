from django.contrib import admin
from .models import Category, GroceryItem, Purchase, ShoppingListItem, OrderGroup, OrderGroupItem, Collection, CollectionItem, Recipe, RecipeIngredient, Product


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'code', 'default_unit', 'is_active']
    search_fields = ['name', 'code', 'aliases']
    list_filter = ['is_active', 'default_unit']
    readonly_fields = ['normalized_name', 'created_at', 'updated_at']


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'created_at']
    search_fields = ['name']
    ordering = ['name']


@admin.register(GroceryItem)
class GroceryItemAdmin(admin.ModelAdmin):
    list_display = ['name', 'user', 'quantity', 'unit', 'current_price', 'minimum_stock', 'is_low_stock']
    list_filter = ['unit', 'created_at']
    search_fields = ['name', 'user__username']
    readonly_fields = ['created_at', 'updated_at']
    fieldsets = (
        ('User & Item Info', {'fields': ('user', 'name')}),
        ('Stock Information', {'fields': ('quantity', 'unit', 'minimum_stock', 'maximum_stock', 'stock_step')}),
        ('Pricing & Dates', {'fields': ('current_price', 'expiry_date')}),
        ('Timestamps', {'fields': ('created_at', 'updated_at')}),
    )

    def is_low_stock(self, obj):
        return obj.is_low_stock()
    is_low_stock.boolean = True
    is_low_stock.short_description = 'Low Stock'


@admin.register(Purchase)
class PurchaseAdmin(admin.ModelAdmin):
    list_display = ['grocery_item', 'user', 'quantity', 'price', 'purchase_date', 'store_name']
    list_filter = ['purchase_date', 'store_name']
    search_fields = ['grocery_item__name', 'user__username', 'store_name']
    readonly_fields = ['created_at']
    fieldsets = (
        ('User & Item', {'fields': ('user', 'grocery_item')}),
        ('Purchase Details', {'fields': ('quantity', 'price', 'store_name', 'purchase_date')}),
        ('Timestamps', {'fields': ('created_at',)}),
    )


@admin.register(ShoppingListItem)
class ShoppingListItemAdmin(admin.ModelAdmin):
    list_display = ['item_name', 'user', 'quantity', 'unit', 'status', 'created_at']
    list_filter = ['status', 'created_at', 'unit']
    search_fields = ['item_name', 'user__username']
    readonly_fields = ['created_at', 'updated_at']
    fieldsets = (
        ('User & Item Info', {'fields': ('user', 'grocery_item', 'item_name')}),
        ('Quantity', {'fields': ('quantity', 'unit')}),
        ('Status', {'fields': ('status',)}),
        ('Timestamps', {'fields': ('created_at', 'updated_at')}),
    )


@admin.register(OrderGroup)
class OrderGroupAdmin(admin.ModelAdmin):
    list_display = ['group_name', 'user', 'status', 'created_at']
    list_filter = ['status', 'created_at']
    search_fields = ['group_name', 'user__username']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(OrderGroupItem)
class OrderGroupItemAdmin(admin.ModelAdmin):
    list_display = ['item_name', 'order_group', 'quantity', 'unit', 'grocery_item']
    list_filter = ['unit']
    search_fields = ['item_name', 'order_group__group_name']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(Recipe)
class RecipeAdmin(admin.ModelAdmin):
    list_display = ['name', 'region', 'category', 'is_vegetarian', 'preparation_time', 'cooking_time', 'default_servings', 'created_at']
    list_filter = ['region', 'category', 'is_vegetarian', 'created_at']
    search_fields = ['name', 'description', 'region']
    readonly_fields = ['created_at', 'updated_at']
    fieldsets = (
        ('Recipe', {'fields': ('name', 'region', 'category', 'is_vegetarian', 'description', 'image')}),
        ('Cooking Details', {'fields': ('preparation_time', 'cooking_time', 'default_servings', 'instructions')}),
        ('Timestamps', {'fields': ('created_at', 'updated_at')}),
    )


@admin.register(RecipeIngredient)
class RecipeIngredientAdmin(admin.ModelAdmin):
    list_display = ['recipe', 'ingredient_name', 'quantity', 'unit']
    list_filter = ['recipe__category', 'unit']
    search_fields = ['ingredient_name', 'recipe__name']
    fieldsets = (
        ('Ingredient', {'fields': ('recipe', 'ingredient_name', 'quantity', 'unit')}),
    )


@admin.register(Collection)
class CollectionAdmin(admin.ModelAdmin):
    list_display = ['name', 'occasion', 'family_size', 'user', 'is_active', 'created_at']
    list_filter = ['occasion', 'is_active', 'created_at']
    search_fields = ['name', 'occasion', 'user__username']
    readonly_fields = ['created_at', 'updated_at']
    fieldsets = (
        ('Collection Info', {'fields': ('user', 'name', 'description', 'occasion')}),
        ('Details', {'fields': ('family_size', 'total_budget', 'is_active')}),
        ('Timestamps', {'fields': ('created_at', 'updated_at')}),
    )


@admin.register(CollectionItem)
class CollectionItemAdmin(admin.ModelAdmin):
    list_display = ['name', 'collection', 'quantity', 'unit', 'estimated_price', 'category', 'is_bought']
    list_filter = ['collection', 'category', 'is_bought']
    search_fields = ['name', 'collection__name', 'category']
    fieldsets = (
        ('Collection & Item', {'fields': ('collection', 'name')}),
        ('Quantity & Unit', {'fields': ('quantity', 'unit')}),
        ('Pricing', {'fields': ('estimated_price',)}),
        ('Details', {'fields': ('category', 'reason', 'is_bought')}),
    )

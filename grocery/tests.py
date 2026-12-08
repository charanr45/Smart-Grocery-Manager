import json
from decimal import Decimal
from tempfile import NamedTemporaryFile
from django.test import TestCase
from django.contrib.auth.models import User
from django.core.management import call_command

from grocery.models import GroceryItem, Recipe, RecipeIngredient, ShoppingListItem, OrderGroup, OrderGroupItem, OrderContact, Shop, CustomerProfile, ShopItem, MarketplaceOrder, Purchase, Product
from grocery.forms import ShopItemForm, ShoppingListItemForm
from grocery.shop_seed import seed_shop_items
from grocery.marketplace_services import create_marketplace_order, process_marketplace_order, accept_partial_order, complete_marketplace_order
from grocery.recipe_logic import normalize_unit, convert_quantity, find_matching_inventory_item, get_recipe_ingredient_status, parse_quantity_unit, clean_shopping_item_name
from grocery.contact_services import normalize_phone_number, build_order_message


class RecipeLogicTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='chef', password='secret123')
        GroceryItem.objects.create(
            user=self.user,
            name='Tomatoes',
            quantity=Decimal('2.00'),
            unit='kg',
            minimum_stock=Decimal('1.00'),
            current_price=Decimal('40.00'),
        )
        GroceryItem.objects.create(
            user=self.user,
            name='Rice',
            quantity=Decimal('1000.00'),
            unit='g',
            minimum_stock=Decimal('200.00'),
            current_price=Decimal('30.00'),
        )

    def test_normalize_unit_maps_common_unit_variants(self):
        self.assertEqual(normalize_unit('L'), 'litre')
        self.assertEqual(normalize_unit('Pcs'), 'pieces')
        self.assertEqual(normalize_unit('tbsp'), 'tbsp')
        self.assertEqual(normalize_unit('grams'), 'g')

    def test_parse_quantity_unit_supports_spaced_and_compact_values(self):
        self.assertEqual(parse_quantity_unit('500 g'), {'quantity': Decimal('500'), 'unit': 'g'})
        self.assertEqual(parse_quantity_unit('500g'), {'quantity': Decimal('500'), 'unit': 'g'})
        self.assertEqual(parse_quantity_unit('0.5 kg'), {'quantity': Decimal('0.5'), 'unit': 'kg'})
        self.assertEqual(parse_quantity_unit('2 packets'), {'quantity': Decimal('2'), 'unit': 'packet'})
        self.assertEqual(parse_quantity_unit('6 pieces'), {'quantity': Decimal('6'), 'unit': 'piece'})

    def test_parse_quantity_unit_rejects_invalid_and_negative_values(self):
        with self.assertRaisesRegex(ValueError, 'Enter quantity and unit'):
            parse_quantity_unit('kg')
        with self.assertRaisesRegex(ValueError, 'Quantity cannot be negative'):
            parse_quantity_unit('-5 kg')

    def test_legacy_quantity_suffix_is_removed_from_item_name(self):
        self.assertEqual(clean_shopping_item_name('Coffee(500g)'), {'name': 'Coffee', 'quantity': Decimal('500'), 'unit': 'g'})
        self.assertEqual(clean_shopping_item_name('Rice 5 kg')['name'], 'Rice')
        self.assertEqual(clean_shopping_item_name('Vitamin B12'), {'name': 'Vitamin B12', 'quantity': None, 'unit': None})

    def test_shopping_form_stores_separate_quantity_and_unit(self):
        form = ShoppingListItemForm(data={'item_name': '  Coffee  ', 'quantity_input': '500 g'})
        self.assertTrue(form.is_valid(), form.errors)
        item = form.save(commit=False)
        self.assertEqual(item.item_name, 'Coffee')
        self.assertEqual(item.quantity, Decimal('500'))
        self.assertEqual(item.unit, 'g')

    def test_shopping_form_cleans_legacy_quantity_in_name(self):
        form = ShoppingListItemForm(data={'item_name': 'Coffee(500g)', 'quantity_input': '1'})
        self.assertTrue(form.is_valid(), form.errors)
        item = form.save(commit=False)
        self.assertEqual((item.item_name, item.quantity, item.unit), ('Coffee', Decimal('500'), 'g'))

    def test_convert_quantity_handles_compatible_units(self):
        self.assertEqual(convert_quantity(Decimal('1'), 'kg', 'g'), Decimal('1000'))
        self.assertEqual(convert_quantity(Decimal('1'), 'litre', 'ml'), Decimal('1000'))
        self.assertEqual(convert_quantity(Decimal('2'), 'tbsp', 'tsp'), Decimal('6'))

    def test_unconvertible_recipe_unit_reports_conversion_required(self):
        flour = GroceryItem.objects.create(
            user=self.user,
            name='Flour',
            quantity=Decimal('0'),
            unit='g',
            minimum_stock=Decimal('100'),
            current_price=Decimal('20'),
        )
        recipe = Recipe.objects.create(name='Test Curry', default_servings=2)
        ingredient = RecipeIngredient.objects.create(recipe=recipe, ingredient_name='Flour', quantity=Decimal('1'), unit='tsp')

        row = get_recipe_ingredient_status(self.user, recipe, ingredient, 2)

        self.assertEqual(row['status'], 'conversion_required')
        self.assertIsNone(row['missing_quantity'])
        self.assertIsNone(row['missing_unit'])
        self.assertTrue(row['needs_conversion'])

    def test_find_matching_inventory_item_handles_plural_variants(self):
        item = find_matching_inventory_item(self.user, 'Tomato')
        self.assertIsNotNone(item)
        self.assertEqual(item.name, 'Tomatoes')

    def test_find_matching_inventory_item_returns_none_for_unrelated_name(self):
        self.assertIsNone(find_matching_inventory_item(self.user, 'A completely unrelated spice'))

    def test_recipe_action_adds_missing_ingredients_to_shopping_list(self):
        recipe = Recipe.objects.create(name='Test Dal', default_servings=2)
        RecipeIngredient.objects.create(recipe=recipe, ingredient_name='Lentils', quantity=Decimal('200'), unit='g')
        client = self.client_class()
        client.force_login(self.user)

        detail_response = client.get(f'/recipes/{recipe.pk}/')
        self.assertEqual(detail_response.status_code, 200)
        csrf_token = detail_response.cookies['csrftoken'].value

        action_response = client.post(
            f'/recipes/{recipe.pk}/action/',
            data='{"action":"add_missing","servings":2}',
            content_type='application/json',
            HTTP_X_CSRFTOKEN=csrf_token,
        )

        self.assertEqual(action_response.status_code, 200)
        self.assertTrue(action_response.json()['success'])
        self.assertTrue(ShoppingListItem.objects.filter(user=self.user, item_name='Lentils').exists())

    def test_dish_assistant_shows_existing_recipes(self):
        for recipe_name in ['Idli', 'Masala Dosa', 'Hyderabadi Biryani', 'Butter Chicken', 'Paneer Butter Masala', 'Extra Recipe']:
            Recipe.objects.create(name=recipe_name)

        self.client.force_login(self.user)
        response = self.client.get('/recipes/')

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context['recipes'].count(), 6)
        self.assertContains(response, 'Extra Recipe')

    def test_shopping_list_keeps_all_pending_items_for_scrollable_queue(self):
        for index in range(6):
            ShoppingListItem.objects.create(
                user=self.user,
                item_name=f'Queue item {index}',
                quantity=Decimal('1'),
                unit='Pcs',
            )

        self.client.force_login(self.user)
        response = self.client.get('/shopping-list/')

        self.assertEqual(response.status_code, 200)
        pending_items = list(response.context['items_to_buy'])
        self.assertEqual(len(pending_items), 6)
        self.assertEqual(pending_items[0].item_name, 'Queue item 0')
        self.assertContains(response, 'items-scroll')

    def test_recipe_update_moves_existing_shopping_item_to_top(self):
        existing = ShoppingListItem.objects.create(
            user=self.user,
            item_name='Rice',
            quantity=Decimal('100'),
            unit='g',
        )
        older = ShoppingListItem.objects.create(
            user=self.user,
            item_name='Oil',
            quantity=Decimal('1'),
            unit='L',
        )
        recipe = Recipe.objects.create(name='Rice Dish', default_servings=2)
        RecipeIngredient.objects.create(recipe=recipe, ingredient_name='Rice', quantity=Decimal('1200'), unit='g')
        RecipeIngredient.objects.create(recipe=recipe, ingredient_name='Salt', quantity=Decimal('100'), unit='g')

        from grocery.recipe_logic import add_missing_recipe_items_to_shopping_list
        add_missing_recipe_items_to_shopping_list(self.user, recipe, 2)

        existing.refresh_from_db()
        older.refresh_from_db()
        self.assertEqual(existing.quantity, Decimal('200'))
        self.assertGreater(existing.updated_at, older.updated_at)
        self.assertNotEqual(existing.pk, older.pk)

    def test_shopping_list_delete_removes_database_record(self):
        ShoppingListItem.objects.create(
            user=self.user,
            item_name='Carrot',
            quantity=Decimal('1'),
            unit='Pcs',
        )
        self.client.force_login(self.user)

        response = self.client.get('/shopping-list/')
        item = ShoppingListItem.objects.get(user=self.user, item_name='Carrot')
        csrf_token = response.cookies['csrftoken'].value
        delete_response = self.client.post(
            f'/shopping-list/{item.pk}/delete/',
            HTTP_X_CSRFTOKEN=csrf_token,
        )

        self.assertEqual(delete_response.status_code, 302)
        self.assertFalse(ShoppingListItem.objects.filter(pk=item.pk).exists())
        refreshed_response = self.client.get('/shopping-list/')
        self.assertNotContains(refreshed_response, 'Carrot')

    def test_shopping_list_delete_uses_exact_id_for_duplicate_names(self):
        first = ShoppingListItem.objects.create(user=self.user, item_name='Coffee', quantity=Decimal('500'), unit='g')
        second = ShoppingListItem.objects.create(user=self.user, item_name='Coffee', quantity=Decimal('1'), unit='kg')
        self.client.force_login(self.user)
        response = self.client.post(f'/shopping-list/{second.pk}/delete/')
        self.assertEqual(response.status_code, 302)
        self.assertTrue(ShoppingListItem.objects.filter(pk=first.pk).exists())
        self.assertFalse(ShoppingListItem.objects.filter(pk=second.pk).exists())

    def test_shopping_list_delete_cannot_remove_another_users_item(self):
        other_user = User.objects.create_user(username='other-list-user', password='secret123')
        other_item = ShoppingListItem.objects.create(user=other_user, item_name='Private Coffee', quantity=Decimal('1'), unit='kg')
        self.client.force_login(self.user)
        response = self.client.post(f'/shopping-list/{other_item.pk}/delete/')
        self.assertEqual(response.status_code, 302)
        self.assertTrue(ShoppingListItem.objects.filter(pk=other_item.pk).exists())

    def test_shopping_list_delete_is_safe_when_repeated(self):
        item = ShoppingListItem.objects.create(user=self.user, item_name='One Time', quantity=Decimal('1'), unit='Pcs')
        self.client.force_login(self.user)
        first_response = self.client.post(f'/shopping-list/{item.pk}/delete/')
        second_response = self.client.post(f'/shopping-list/{item.pk}/delete/')
        self.assertEqual(first_response.status_code, 302)
        self.assertEqual(second_response.status_code, 302)
        self.assertFalse(ShoppingListItem.objects.filter(pk=item.pk).exists())

    def test_shopping_list_delete_preserves_order_and_inventory(self):
        shopping_item = ShoppingListItem.objects.create(user=self.user, item_name='Rice', quantity=Decimal('5'), unit='kg')
        inventory_item = GroceryItem.objects.get(user=self.user, name='Rice')
        order_group = OrderGroup.objects.create(user=self.user, group_name='Historical Order')
        order_item = OrderGroupItem.objects.create(order_group=order_group, shopping_list_item=shopping_item, item_name='Rice', quantity=Decimal('5'), unit='kg')
        self.client.force_login(self.user)
        self.client.post(f'/shopping-list/{shopping_item.pk}/delete/')
        order_item.refresh_from_db()
        self.assertIsNone(order_item.shopping_list_item_id)
        self.assertTrue(OrderGroup.objects.filter(pk=order_group.pk).exists())
        self.assertTrue(GroceryItem.objects.filter(pk=inventory_item.pk).exists())

    def test_inventory_renders_expiring_section(self):
        self.client.force_login(self.user)

        response = self.client.get('/inventory/')

        self.assertContains(response, 'Expiring in the Next 7 Days')


class OrderContactTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='contactuser', password='secret123')
        self.shop = Shop.objects.create(
            owner=self.user,
            name='ABC Grocery',
            address='Main Road',
            city='Bangalore',
            latitude=Decimal('12.9716'),
            longitude=Decimal('77.5946'),
            phone_number='+919876543210',
        )
        self.order_group = OrderGroup.objects.create(user=self.user, group_name='Order #15', status='open')
        OrderGroupItem.objects.create(
            order_group=self.order_group,
            item_name='Rice',
            quantity=Decimal('5.00'),
            unit='kg',
        )
        OrderGroupItem.objects.create(
            order_group=self.order_group,
            item_name='Milk',
            quantity=Decimal('2.00'),
            unit='liters',
        )

    def test_phone_number_normalization_handles_indian_formats(self):
        self.assertEqual(normalize_phone_number('9876543210'), '+919876543210')
        self.assertEqual(normalize_phone_number('+91 9876543210'), '+919876543210')
        self.assertEqual(normalize_phone_number('+91-9876543210'), '+919876543210')

    def test_build_order_message_uses_order_data(self):
        message = build_order_message(self.order_group, self.shop)
        self.assertIn('Order: #', message)
        self.assertIn('Rice - 5.00 kg', message)
        self.assertIn('Milk - 2.00 liters', message)

    def test_order_contact_send_requires_valid_phone_number(self):
        self.client.force_login(self.user)
        response = self.client.post(
            f'/order/{self.order_group.pk}/contact/',
            {'phone_number': '123', 'contact_method': 'whatsapp'}
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Please enter a valid phone number.')

class CanonicalProductManagementTests(TestCase):

    def test_import_products_creates_one_canonical_record_for_each_product(self):
        with NamedTemporaryFile('w', newline='', suffix='.csv', delete=False) as csv_file:
            csv_file.write('code,name,aliases,default_unit\n')
            csv_file.write('P-1001,Tomato,"tomatoes,tomato",kg\n')
            csv_file.write('P-1002,Tomato,Fresh Tomato,kg\n')
            csv_path = csv_file.name

        try:
            call_command('import_products', csv_path=csv_path)
        finally:
            import os
            os.unlink(csv_path)

        product = Product.objects.filter(normalized_name='tomato').first()
        self.assertIsNotNone(product)
        self.assertEqual(Product.objects.filter(normalized_name='tomato').count(), 1)
        self.assertIn('tomatoes', product.aliases)
        self.assertEqual(product.default_unit, 'kg')

    def test_normalize_accounts_trims_usernames_and_emails_without_deleting_accounts(self):
        user = User.objects.create_user(username='  Alice  ', email='  Alice@example.com  ', password='secret123')

        call_command('normalize_accounts', dry_run=False)
        user.refresh_from_db()

        self.assertEqual(user.username, 'Alice')
        self.assertEqual(user.email, 'Alice@example.com')
        self.assertEqual(User.objects.filter(username='Alice').count(), 1)

    def test_product_resolution_and_low_stock_quantity_workflow(self):
        user = User.objects.create_user(username='product-user', password='secret123')
        product = Product.objects.create(name='Coffee', aliases=['coffee 500g'], default_unit='piece')
        inventory = GroceryItem.objects.create(
            user=user, product=product, name='legacy coffee', quantity=Decimal('1'), unit='piece',
            minimum_stock=Decimal('5'), current_price=Decimal('10'),
        )

        self.assertEqual(Product.resolve_by_name('COFFEE 500g'), product)
        self.client.force_login(user)
        response = self.client.post(f'/dashboard/add-low-stock/{inventory.pk}/', {'required_quantity': '8'})

        self.assertEqual(response.status_code, 302)
        shopping_item = ShoppingListItem.objects.get(user=user, product=product)
        self.assertEqual(shopping_item.quantity, Decimal('8'))
        self.assertEqual(shopping_item.unit, 'piece')

    def test_normalize_product_references_preserves_legacy_rows(self):
        user = User.objects.create_user(username='legacy-user', password='secret123')
        product = Product.objects.create(name='Rice', default_unit='kg')
        inventory = GroceryItem.objects.create(
            user=user, name='rice', quantity=Decimal('2'), unit='kg', minimum_stock=Decimal('1'), current_price=Decimal('20'),
        )
        ShoppingListItem.objects.create(user=user, item_name='RICE', quantity=Decimal('3'), unit='kg')

        call_command('normalize_product_references', apply=True)
        inventory.refresh_from_db()

        self.assertEqual(inventory.product_id, product.pk)
        self.assertEqual(inventory.name, 'Rice')
        self.assertTrue(ShoppingListItem.objects.filter(product=product, item_name='Rice').exists())


class ShopOwnerNotificationTests(TestCase):
    def setUp(self):
        self.shop_owner = User.objects.create_user(username='shopowner', password='secret123')
        self.customer = User.objects.create_user(username='customer', password='secret123')
        self.shop = Shop.objects.create(
            owner=self.shop_owner,
            name='ABC Grocery',
            address='Main Road',
            city='Bangalore',
            latitude=Decimal('12.9716'),
            longitude=Decimal('77.5946'),
            phone_number='+919876543210',
        )
        self.order_group = OrderGroup.objects.create(user=self.customer, group_name='Order #77', status='open')
        self.contact = OrderContact.objects.create(
            order=self.order_group,
            shop=self.shop,
            customer=self.customer,
            phone_number='+919876543210',
            contact_method='whatsapp',
            message='Test order message',
            status='sent',
            provider_message_id='msg_123',
        )

    def test_shop_owner_dashboard_shows_order_notifications(self):
        self.client.force_login(self.shop_owner)
        response = self.client.get('/shop-owner/dashboard/')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'ABC Grocery')
        self.assertContains(response, 'Order #77')

    def test_whatsapp_webhook_updates_delivery_status(self):
        payload = {'id': 'msg_123', 'status': 'delivered'}
        response = self.client.post(
            '/webhooks/whatsapp/',
            data=json.dumps(payload),
            content_type='application/json',
            HTTP_X_WEBHOOK_SECRET='test-secret',
        )
        self.assertEqual(response.status_code, 200)
        self.contact.refresh_from_db()
        self.assertEqual(self.contact.status, 'delivered')


class OrderGroupTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='orderuser', password='secret123')
        self.inventory_item = GroceryItem.objects.create(
            user=self.user,
            name='Rice',
            quantity=Decimal('2.00'),
            unit='kg',
            minimum_stock=Decimal('1.00'),
            current_price=Decimal('40.00'),
        )
        self.shopping_item = ShoppingListItem.objects.create(
            user=self.user,
            grocery_item=self.inventory_item,
            item_name='Rice',
            quantity=Decimal('5.00'),
            unit='kg',
            status='pending',
        )

    def test_order_group_bought_updates_inventory_and_removes_shopping_item(self):
        order_group = OrderGroup.objects.create(user=self.user, group_name='Weekly Grocery Purchase', status='open')
        OrderGroupItem.objects.create(
            order_group=order_group,
            shopping_list_item=self.shopping_item,
            grocery_item=self.inventory_item,
            item_name='Rice',
            quantity=Decimal('5.00'),
            unit='kg',
        )

        self.client.force_login(self.user)
        response = self.client.post(f'/order/{order_group.pk}/bought/')

        self.assertEqual(response.status_code, 302)
        self.inventory_item.refresh_from_db()
        self.assertEqual(self.inventory_item.quantity, Decimal('7.00'))
        self.assertEqual(OrderGroup.objects.get(pk=order_group.pk).status, 'bought')
        self.assertFalse(ShoppingListItem.objects.filter(pk=self.shopping_item.pk).exists())

    def test_order_group_update_changes_name_and_quantity(self):
        order_group = OrderGroup.objects.create(user=self.user, group_name='Old Name', status='open')
        order_group_item = OrderGroupItem.objects.create(order_group=order_group, shopping_list_item=self.shopping_item, grocery_item=self.inventory_item, item_name='Rice', quantity=Decimal('5.00'), unit='kg')
        self.client.force_login(self.user)
        response = self.client.post(f'/order/{order_group.pk}/update/', {'group_name': 'Updated Group', f'quantity_{order_group_item.pk}': '7.5'})
        self.assertEqual(response.status_code, 302)
        order_group.refresh_from_db()
        order_group_item.refresh_from_db()
        self.assertEqual(order_group.group_name, 'Updated Group')
        self.assertEqual(order_group_item.quantity, Decimal('7.50'))

    def test_add_items_as_group_creates_order_from_all_pending_shopping_items(self):
        second_item = ShoppingListItem.objects.create(user=self.user, item_name='Milk', quantity=Decimal('2.00'), unit='liters', status='pending')
        self.client.force_login(self.user)
        response = self.client.post('/shopping-list/create-order-group/', follow=True)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(OrderGroup.objects.filter(user=self.user, status='open').count(), 1)
        group = OrderGroup.objects.filter(user=self.user).latest('created_at')
        self.assertTrue(group.group_name.startswith('Order #'))
        self.assertEqual(group.items.count(), 2)
        self.assertTrue(group.items.filter(item_name='Rice').exists())
        self.assertTrue(group.items.filter(item_name='Milk').exists())
        self.assertEqual(response.redirect_chain[-1][0], '/order/')
        self.assertFalse(ShoppingListItem.objects.filter(pk=self.shopping_item.pk).exists())
        self.assertFalse(ShoppingListItem.objects.filter(pk=second_item.pk).exists())


class MarketplaceWorkflowTests(TestCase):
    def setUp(self):
        self.customer = User.objects.create_user(username='market-customer', password='secret123')
        self.owner = User.objects.create_user(username='market-owner', password='secret123')
        CustomerProfile.objects.create(user=self.customer, latitude=Decimal('12.971600'), longitude=Decimal('77.594600'))
        self.shop = Shop.objects.create(owner=self.owner, name='Near Shop', latitude=Decimal('12.980000'), longitude=Decimal('77.600000'))
        self.far_shop = Shop.objects.create(owner=User.objects.create_user(username='far-owner'), name='Far Shop', latitude=Decimal('13.050000'), longitude=Decimal('77.600000'))
        self.rice = ShopItem.objects.create(shop=self.shop, product_name='Rice', unit='kg', available_quantity=Decimal('5'), price=Decimal('60'), discount_type='percent', discount_value=Decimal('10'))
        self.milk = ShopItem.objects.create(shop=self.shop, product_name='Milk', unit='L', available_quantity=Decimal('0'), price=Decimal('30'))
        self.rice_list = ShoppingListItem.objects.create(user=self.customer, item_name='Rice', quantity=Decimal('2'), unit='kg')
        self.milk_list = ShoppingListItem.objects.create(user=self.customer, item_name='Milk', quantity=Decimal('1'), unit='L')

    def test_nearby_shops_filters_and_sorts_by_radius(self):
        self.client.force_login(self.customer)
        response = self.client.get('/shops/')
        self.assertContains(response, 'Near Shop')
        self.assertNotContains(response, 'Far Shop')

    def test_partial_order_creates_processed_order_and_completion_is_idempotent(self):
        order = create_marketplace_order(self.customer, self.shop, [self.rice_list, self.milk_list])
        process_marketplace_order(order)
        order.refresh_from_db()
        self.assertEqual(order.status, 'waiting_confirmation')
        processed = accept_partial_order(order)
        self.assertEqual(processed.items.count(), 1)
        processed.status = 'ready'
        processed.save(update_fields=['status'])
        complete_marketplace_order(processed)
        complete_marketplace_order(processed)
        grocery_item = GroceryItem.objects.get(user=self.customer, name='Rice')
        self.assertEqual(grocery_item.quantity, Decimal('2'))
        self.assertEqual(processed.items.first().final_unit_price, Decimal('54.00'))

    def test_shopkeeper_pages_are_not_available_to_customer(self):
        self.client.force_login(self.customer)
        response = self.client.get('/shop-owner/products/')
        self.assertRedirects(response, '/')

    def test_fixed_discount_cannot_exceed_price(self):
        form = ShopItemForm(data={
            'product_name': 'Oil', 'unit': 'L', 'available_quantity': '2',
            'price': '10', 'discount_type': 'fixed', 'discount_value': '11',
            'is_available': 'on',
        })
        self.assertFalse(form.is_valid())
        self.assertIn('discount_value', form.errors)

    def test_shopkeeper_can_update_owned_shop_location(self):
        self.client.force_login(self.owner)
        response = self.client.post('/shop-owner/profile/edit/', {
            'name': 'Near Shop', 'address': 'Updated Road', 'city': 'Bangalore',
            'phone_number': '', 'latitude': '12.975000', 'longitude': '77.595000',
        })
        self.assertRedirects(response, '/shop-owner/profile/edit/')
        self.shop.refresh_from_db()
        self.assertEqual(self.shop.latitude, Decimal('12.975000'))

    def test_shop_items_are_seeded_once_and_not_for_customers(self):
        empty_shop = Shop.objects.create(owner=User.objects.create_user(username='empty-owner'), name='Empty Shop')
        self.assertEqual(seed_shop_items(empty_shop), 20)
        self.assertEqual(seed_shop_items(empty_shop), 0)
        self.assertEqual(ShopItem.objects.filter(shop=empty_shop).count(), 20)
        self.assertFalse(GroceryItem.objects.filter(user=self.customer).exists())

    def test_sidebar_is_role_specific(self):
        self.client.force_login(self.customer)
        customer_page = self.client.get('/shopping-list/')
        self.assertContains(customer_page, 'Shopping List')
        self.assertNotContains(customer_page, 'My Shop Items')
        self.assertNotContains(customer_page, 'Dish Assistant')
        self.assertNotContains(customer_page, 'Expenses')
        self.client.force_login(self.owner)
        shopkeeper_page = self.client.get('/shop-owner/dashboard/')
        self.assertContains(shopkeeper_page, 'My Shop Items')
        self.assertContains(shopkeeper_page, 'Pending Local Orders')
        self.assertNotContains(shopkeeper_page, 'Shopping List')
        self.assertNotContains(shopkeeper_page, 'Dish Assistant')
        self.assertNotContains(shopkeeper_page, 'Expenses')

    def test_customer_shopping_list_delete_does_not_change_shop_item(self):
        shopping_item = ShoppingListItem.objects.create(user=self.customer, item_name='Rice', quantity=Decimal('1'), unit='kg')
        original_stock = self.rice.available_quantity
        self.client.force_login(self.customer)
        response = self.client.post(f'/shopping-list/{shopping_item.pk}/delete/')
        self.assertEqual(response.status_code, 302)
        self.rice.refresh_from_db()
        self.assertEqual(self.rice.available_quantity, original_stock)

    def test_shared_order_confirmation_completion_updates_customer_once(self):
        GroceryItem.objects.create(
            user=self.customer,
            name='Rice',
            quantity=Decimal('2'),
            unit='kg',
            minimum_stock=Decimal('1'),
            current_price=Decimal('40'),
        )
        GroceryItem.objects.create(
            user=self.customer,
            name='Milk',
            quantity=Decimal('1'),
            unit='L',
            minimum_stock=Decimal('1'),
            current_price=Decimal('30'),
        )
        self.milk.available_quantity = Decimal('5')
        self.milk.save()
        order = create_marketplace_order(self.customer, self.shop, [self.rice_list, self.milk_list])
        original_order_id = order.pk

        process_marketplace_order(order)
        order.refresh_from_db()
        self.assertEqual(order.status, 'confirmed')
        self.assertEqual(GroceryItem.objects.get(user=self.customer, name='Rice').quantity, Decimal('2'))
        self.assertEqual(GroceryItem.objects.get(user=self.customer, name='Milk').quantity, Decimal('1'))

        self.client.force_login(self.owner)
        response = self.client.post(f'/shop-owner/marketplace-orders/{order.pk}/complete/')
        self.assertRedirects(response, '/shop-owner/marketplace-orders/')
        order.refresh_from_db()
        self.assertEqual(order.pk, original_order_id)
        self.assertEqual(order.status, 'completed')
        self.assertEqual(GroceryItem.objects.get(user=self.customer, name='Rice').quantity, Decimal('4'))
        self.assertEqual(GroceryItem.objects.get(user=self.customer, name='Milk').quantity, Decimal('2'))
        self.assertEqual(Purchase.objects.filter(user=self.customer, store_name=self.shop.name).count(), 2)

        self.client.post(f'/shop-owner/marketplace-orders/{order.pk}/complete/')
        self.assertEqual(GroceryItem.objects.get(user=self.customer, name='Rice').quantity, Decimal('4'))
        self.assertEqual(GroceryItem.objects.get(user=self.customer, name='Milk').quantity, Decimal('2'))
        self.assertEqual(Purchase.objects.filter(user=self.customer, store_name=self.shop.name).count(), 2)
        self.client.force_login(self.customer)
        customer_page = self.client.get(f'/marketplace/orders/{order.pk}/')
        self.assertContains(customer_page, 'Completed')

    def test_shopkeeper_cannot_complete_another_shops_order(self):
        other_owner = User.objects.create_user(username='other-market-owner', password='secret123')
        other_shop = Shop.objects.create(owner=other_owner, name='Other Shop', active=True)
        ShopItem.objects.create(shop=other_shop, product_name='Rice', unit='kg', available_quantity=Decimal('5'), price=Decimal('60'))
        order = create_marketplace_order(self.customer, other_shop, [self.rice_list])
        order.status = 'confirmed'
        order.save(update_fields=['status'])

        self.client.force_login(self.owner)
        response = self.client.post(f'/shop-owner/marketplace-orders/{order.pk}/complete/')
        self.assertEqual(response.status_code, 404)
        order.refresh_from_db()
        self.assertEqual(order.status, 'confirmed')

    def test_partial_availability_tracks_confirmed_and_remaining_quantities(self):
        self.rice.available_quantity = Decimal('3')
        self.rice.save(update_fields=['available_quantity'])
        self.rice_list.quantity = Decimal('5')
        self.rice_list.save(update_fields=['quantity'])

        order = create_marketplace_order(self.customer, self.shop, [self.rice_list])
        process_marketplace_order(order)
        order.refresh_from_db()

        item = order.items.get()
        self.assertEqual(item.confirmed_quantity, Decimal('3'))
        self.assertEqual(item.remaining_quantity, Decimal('2'))
        self.assertEqual(item.status, 'partially_available')
        self.assertEqual(order.status, 'waiting_confirmation')

        accepted = accept_partial_order(order)
        self.assertEqual(accepted.items.get().confirmed_quantity, Decimal('3'))
        self.assertEqual(accepted.items.get().remaining_quantity, Decimal('2'))
        self.assertEqual(accepted.status, 'confirmed')

    def test_complete_marketplace_order_is_idempotent_and_only_applies_confirmed_quantity(self):
        GroceryItem.objects.create(
            user=self.customer,
            name='Rice',
            quantity=Decimal('2'),
            unit='kg',
            minimum_stock=Decimal('1'),
            current_price=Decimal('40'),
        )
        self.rice.available_quantity = Decimal('3')
        self.rice.save(update_fields=['available_quantity'])
        self.rice_list.quantity = Decimal('5')
        self.rice_list.save(update_fields=['quantity'])

        order = create_marketplace_order(self.customer, self.shop, [self.rice_list])
        process_marketplace_order(order)
        accept_partial_order(order)
        order.status = 'confirmed'
        order.save(update_fields=['status'])

        complete_marketplace_order(order)
        complete_marketplace_order(order)

        self.rice.refresh_from_db()
        customer_item = GroceryItem.objects.get(user=self.customer, name='Rice')
        self.assertEqual(self.rice.available_quantity, Decimal('0'))
        self.assertEqual(customer_item.quantity, Decimal('5'))
        self.assertEqual(Purchase.objects.filter(user=self.customer, store_name=self.shop.name).count(), 1)
        purchase = Purchase.objects.get(user=self.customer, store_name=self.shop.name)
        self.assertEqual(purchase.quantity, Decimal('3'))

    def test_shopkeeper_cancellation_does_not_update_inventory(self):
        inventory = GroceryItem.objects.create(
            user=self.customer,
            name='Rice',
            quantity=Decimal('2'),
            unit='kg',
            minimum_stock=Decimal('1'),
            current_price=Decimal('40'),
        )
        order = create_marketplace_order(self.customer, self.shop, [self.rice_list])
        self.client.force_login(self.owner)
        response = self.client.post(f'/shop-owner/marketplace-orders/{order.pk}/cancelled/')
        self.assertRedirects(response, '/shop-owner/marketplace-orders/')
        order.refresh_from_db()
        inventory.refresh_from_db()
        self.assertEqual(order.status, 'cancelled')
        self.assertEqual(inventory.quantity, Decimal('2'))
        self.assertFalse(Purchase.objects.filter(user=self.customer, store_name=self.shop.name).exists())

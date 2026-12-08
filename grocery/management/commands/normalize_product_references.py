from django.core.management.base import BaseCommand
from django.db import transaction

from grocery.models import GroceryItem, MarketplaceOrderItem, OrderGroupItem, Product, Purchase, RecipeIngredient, ShopItem, ShoppingListItem


class Command(BaseCommand):
    help = 'Resolve legacy grocery names to canonical Product records without deleting data.'

    def add_arguments(self, parser):
        parser.add_argument('--apply', action='store_true', help='Persist resolved references. Without this flag, report only.')

    def handle(self, *args, **options):
        changes = []
        unresolved = []

        def resolve(record, value, field_name):
            product = Product.resolve_by_name(value)
            if product is None:
                unresolved.append((record.__class__.__name__, record.pk, value))
                return
            if getattr(record, f'{field_name}_id') != product.pk:
                changes.append((record, field_name, product))

        for item in GroceryItem.objects.all().order_by('pk'):
            resolve(item, item.name, 'product')
        for item in ShoppingListItem.objects.all().order_by('pk'):
            resolve(item, item.item_name, 'product')
        for item in ShopItem.objects.all().order_by('pk'):
            resolve(item, item.product_name, 'product')
        for item in MarketplaceOrderItem.objects.all().order_by('pk'):
            resolve(item, item.product_name, 'product')
        for item in OrderGroupItem.objects.all().order_by('pk'):
            resolve(item, item.item_name, 'product')
        for item in RecipeIngredient.objects.all().order_by('pk'):
            resolve(item, item.ingredient_name, 'product')
        for purchase in Purchase.objects.select_related('grocery_item').all().order_by('pk'):
            if purchase.grocery_item.product_id and purchase.product_id != purchase.grocery_item.product_id:
                changes.append((purchase, 'product', purchase.grocery_item.product))
            elif not purchase.grocery_item.product_id:
                resolve(purchase, purchase.grocery_item.name, 'product')

        for model_name, pk, value in unresolved:
            self.stdout.write(f'Unresolved product: {model_name} #{pk}: {value!r}')
        self.stdout.write(f'Found {len(changes)} reference(s) to resolve and {len(unresolved)} unresolved record(s).')

        if not options['apply']:
            self.stdout.write('Dry run only. Re-run with --apply to persist resolved references.')
            return

        with transaction.atomic():
            for record, field_name, product in changes:
                setattr(record, field_name, product)
                if isinstance(record, GroceryItem):
                    record.name = product.name
                    record.unit = product.canonical_unit
                    record.save(update_fields=['product', 'name', 'unit', 'updated_at'])
                elif isinstance(record, ShoppingListItem):
                    record.item_name = product.name
                    record.unit = product.canonical_unit
                    record.save(update_fields=['product', 'item_name', 'unit', 'updated_at'])
                elif isinstance(record, ShopItem):
                    record.product_name = product.name
                    record.unit = product.canonical_unit
                    record.save(update_fields=['product', 'product_name', 'unit', 'updated_at'])
                elif isinstance(record, MarketplaceOrderItem):
                    record.product_name = product.name
                    record.unit = product.canonical_unit
                    record.save(update_fields=['product', 'product_name', 'unit'])
                elif isinstance(record, OrderGroupItem):
                    record.item_name = product.name
                    record.unit = product.canonical_unit
                    record.save(update_fields=['product', 'item_name', 'unit', 'updated_at'])
                elif isinstance(record, RecipeIngredient):
                    record.ingredient_name = product.name
                    record.unit = product.canonical_unit
                    record.save(update_fields=['product', 'ingredient_name', 'unit'])
                else:
                    record.save(update_fields=['product'])

        self.stdout.write(self.style.SUCCESS(f'Normalized {len(changes)} product reference(s).'))

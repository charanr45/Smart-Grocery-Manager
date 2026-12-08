from django.core.management.base import BaseCommand
from django.db import transaction

from grocery.models import ShoppingListItem
from grocery.recipe_logic import clean_shopping_item_name


class Command(BaseCommand):
    help = 'Report or safely normalize quantity suffixes embedded in shopping-list names.'

    def add_arguments(self, parser):
        parser.add_argument('--apply', action='store_true', help='Persist the proposed changes.')

    def handle(self, *args, **options):
        changes = []
        for item in ShoppingListItem.objects.all().order_by('pk'):
            cleaned = clean_shopping_item_name(item.item_name)
            if cleaned['quantity'] is None:
                continue
            changes.append((item, cleaned))

        for item, cleaned in changes:
            self.stdout.write(f'{item.pk}: {item.item_name} -> {cleaned["name"]}, {cleaned["quantity"]} {cleaned["unit"]}')

        if options['apply']:
            with transaction.atomic():
                for item, cleaned in changes:
                    item.item_name = cleaned['name']
                    item.quantity = cleaned['quantity']
                    item.unit = cleaned['unit']
                    item.save(update_fields=['item_name', 'quantity', 'unit', 'updated_at'])
            self.stdout.write(self.style.SUCCESS(f'Normalized {len(changes)} shopping-list item(s).'))
        else:
            self.stdout.write(f'Found {len(changes)} item(s). Re-run with --apply to save changes.')

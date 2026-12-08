from django.core.management.base import BaseCommand
from grocery.models import Category


class Command(BaseCommand):
    help = 'Initialize categories for the grocery app'

    def handle(self, *args, **options):
        categories = [
            'Vegetables',
            'Fruits',
            'Dairy',
            'Rice & Grains',
            'Pulses',
            'Snacks',
            'Beverages',
            'Household Items',
            'Spices',
            'Oils & Condiments',
        ]

        for cat_name in categories:
            category, created = Category.objects.get_or_create(name=cat_name)
            if created:
                self.stdout.write(
                    self.style.SUCCESS(f'Created category: {cat_name}')
                )
            else:
                self.stdout.write(f'Category already exists: {cat_name}')

        self.stdout.write(
            self.style.SUCCESS('Categories initialized successfully!')
        )

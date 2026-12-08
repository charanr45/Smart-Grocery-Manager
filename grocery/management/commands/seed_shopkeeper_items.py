from django.core.management.base import BaseCommand, CommandError
from django.contrib.auth.models import User

from grocery.models import Shop
from grocery.shop_seed import seed_shop_items


class Command(BaseCommand):
    help = 'Seed default grocery items for a shopkeeper with an empty inventory.'

    def add_arguments(self, parser):
        parser.add_argument('--username', required=True)

    def handle(self, *args, **options):
        try:
            user = User.objects.get(username=options['username'])
            shop = Shop.objects.get(owner=user, active=True)
        except (User.DoesNotExist, Shop.DoesNotExist):
            raise CommandError('An active shopkeeper account was not found for that username.')
        created = seed_shop_items(shop)
        self.stdout.write(self.style.SUCCESS(f'Created {created} default item(s) for {shop.name}.'))

import csv

from django.core.management.base import BaseCommand, CommandError

from grocery.models import Product


class Command(BaseCommand):
    help = 'Import a product catalog CSV into the canonical Product master.'

    def add_arguments(self, parser):
        parser.add_argument('csv_path', nargs='?', default='')

    def handle(self, *args, **options):
        csv_path = options.get('csv_path') or options.get('path')
        if not csv_path:
            raise CommandError('Provide a CSV file path, for example: python manage.py import_products path/to/products.csv')

        created = 0
        updated = 0
        with open(csv_path, newline='', encoding='utf-8') as handle:
            reader = csv.DictReader(handle)
            for row in reader:
                if not row:
                    continue
                name = (row.get('name') or row.get('product_name') or '').strip()
                if not name:
                    continue

                aliases = []
                alias_value = row.get('aliases') or row.get('alias') or ''
                if alias_value:
                    aliases.extend([item.strip() for item in alias_value.split(',') if item.strip()])
                aliases.extend([name])
                aliases = list(dict.fromkeys(alias_value and [a for a in aliases if a] or []))

                product, was_created = Product.objects.get_or_create(
                    normalized_name=Product.normalize_name(name),
                    defaults={
                        'name': name,
                        'code': (row.get('code') or '').strip() or None,
                        'aliases': aliases,
                        'default_unit': (row.get('default_unit') or row.get('unit') or 'Pcs').strip() or 'Pcs',
                        'description': (row.get('description') or '').strip(),
                    },
                )

                if not was_created:
                    updated += 1
                else:
                    created += 1

                product.name = product.name or name
                incoming_code = (row.get('code') or '').strip() or None
                if product.code is None:
                    product.code = incoming_code
                product.default_unit = (row.get('default_unit') or row.get('unit') or product.default_unit).strip() or product.default_unit
                product.description = (row.get('description') or '').strip() or product.description
                product.aliases = list(dict.fromkeys(aliases + list(product.aliases or [])))
                product.save()

        self.stdout.write(self.style.SUCCESS(f'Imported product catalog: {created} created, {updated} updated.'))

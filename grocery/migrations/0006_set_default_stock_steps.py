from django.db import migrations
from decimal import Decimal


def set_default_stock_steps(apps, schema_editor):
    GroceryItem = apps.get_model('grocery', 'GroceryItem')
    steps = {
        'kg': Decimal('0.20'),
        'g': Decimal('0.10'),
        'L': Decimal('0.50'),
        'ml': Decimal('0.10'),
    }
    for item in GroceryItem.objects.all():
        item.stock_step = steps.get(item.unit, Decimal('1.00'))
        item.save(update_fields=['stock_step'])


class Migration(migrations.Migration):
    dependencies = [
        ('grocery', '0005_groceryitem_stock_step_alter_shoppinglistitem_status'),
    ]

    operations = [
        migrations.RunPython(set_default_stock_steps, migrations.RunPython.noop),
    ]
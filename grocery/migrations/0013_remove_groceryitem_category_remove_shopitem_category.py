from django.db import migrations


class Migration(migrations.Migration):
    dependencies = [
        ('grocery', '0012_shop_active_customerprofile_marketplaceorder_and_more'),
    ]

    operations = [
        migrations.RemoveField(
            model_name='groceryitem',
            name='category',
        ),
        migrations.RemoveField(
            model_name='shopitem',
            name='category',
        ),
    ]
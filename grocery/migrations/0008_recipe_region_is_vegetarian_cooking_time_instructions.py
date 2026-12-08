from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('grocery', '0007_recipe_recipeingredient'),
    ]

    operations = [
        migrations.AddField(
            model_name='recipe',
            name='region',
            field=models.CharField(default='India', max_length=100),
        ),
        migrations.AddField(
            model_name='recipe',
            name='is_vegetarian',
            field=models.BooleanField(default=True),
        ),
        migrations.AddField(
            model_name='recipe',
            name='cooking_time',
            field=models.PositiveIntegerField(default=20),
        ),
        migrations.AddField(
            model_name='recipe',
            name='instructions',
            field=models.TextField(blank=True, default=''),
        ),
    ]

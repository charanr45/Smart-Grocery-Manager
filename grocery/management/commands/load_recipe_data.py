from decimal import Decimal

from django.core.management.base import BaseCommand

from grocery.models import Recipe, RecipeIngredient


class Command(BaseCommand):
    help = 'Load a large Indian recipe database for the dish assistant.'

    def handle(self, *args, **options):
        recipes = [
            {
                'name': 'Idli', 'region': 'Tamil Nadu', 'category': 'South Indian', 'is_vegetarian': True,
                'description': 'Soft steamed rice cakes made from fermented rice and lentil batter.',
                'preparation_time': 20, 'cooking_time': 15, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1631452180519-c014fe946bc7?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Rice', Decimal('250'), 'g'), ('Urad Dal', Decimal('100'), 'g'), ('Fenugreek', Decimal('1'), 'tsp'), ('Salt', Decimal('1'), 'tsp')],
                'instructions': 'Soak rice and urad dal separately. Grind to a smooth batter, add fenugreek, and ferment overnight. Add salt, pour into idli moulds, and steam until fluffy.'
            },
            {
                'name': 'Masala Dosa', 'region': 'Karnataka', 'category': 'South Indian', 'is_vegetarian': True,
                'description': 'Crispy rice-and-lentil dosa filled with spiced potato masala.',
                'preparation_time': 30, 'cooking_time': 25, 'default_servings': 2,
                'image': 'https://images.unsplash.com/photo-1631452180519-c014fe946bc7?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Rice', Decimal('250'), 'g'), ('Urad Dal', Decimal('100'), 'g'), ('Potato', Decimal('200'), 'g'), ('Onion', Decimal('1'), 'pieces'), ('Mustard Seeds', Decimal('1'), 'tsp'), ('Oil', Decimal('2'), 'tbsp'), ('Green Chili', Decimal('1'), 'pieces')],
                'instructions': 'Ferment dosa batter overnight. Cook a thin dosa, fill with potato masala, and fold. Serve hot with chutney and sambar.'
            },
            {
                'name': 'Plain Dosa', 'region': 'Karnataka', 'category': 'South Indian', 'is_vegetarian': True,
                'description': 'Classic crisp dosa made from fermented rice and lentil batter.',
                'preparation_time': 25, 'cooking_time': 20, 'default_servings': 2,
                'image': 'https://images.unsplash.com/photo-1631452180519-c014fe946bc7?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Rice', Decimal('300'), 'g'), ('Urad Dal', Decimal('100'), 'g'), ('Salt', Decimal('1'), 'tsp'), ('Oil', Decimal('2'), 'tbsp')],
                'instructions': 'Prepare and ferment batter. Pour on a hot griddle, spread thin, drizzle oil, and cook until crisp.'
            },
            {
                'name': 'Rava Dosa', 'region': 'Karnataka', 'category': 'South Indian', 'is_vegetarian': True,
                'description': 'Quick semolina dosa with a crispy texture and a light, savory taste.',
                'preparation_time': 20, 'cooking_time': 20, 'default_servings': 2,
                'image': 'https://images.unsplash.com/photo-1559847844-5315695dadae?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Semolina', Decimal('200'), 'g'), ('Rice Flour', Decimal('100'), 'g'), ('Onion', Decimal('1'), 'pieces'), ('Green Chili', Decimal('1'), 'pieces'), ('Cumin', Decimal('1'), 'tsp'), ('Oil', Decimal('2'), 'tbsp')],
                'instructions': 'Mix semolina, rice flour, and water to a thin batter. Let it rest, add onion and chili, and cook thin dosas on a skillet.'
            },
            {
                'name': 'Set Dosa', 'region': 'Karnataka', 'category': 'South Indian', 'is_vegetarian': True,
                'description': 'Small, soft and thick dosas famous in Karnataka.',
                'preparation_time': 25, 'cooking_time': 20, 'default_servings': 3,
                'image': 'https://images.unsplash.com/photo-1589302168068-964664d93dc0?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Rice', Decimal('300'), 'g'), ('Urad Dal', Decimal('100'), 'g'), ('Salt', Decimal('1'), 'tsp'), ('Oil', Decimal('2'), 'tbsp')],
                'instructions': 'Prepare the batter, ferment it, and cook small thick dosas. Serve with coconut chutney and sambar.'
            },
            {
                'name': 'Onion Dosa', 'region': 'Karnataka', 'category': 'South Indian', 'is_vegetarian': True,
                'description': 'Dosa topped with onions, green chili, and spices.',
                'preparation_time': 20, 'cooking_time': 15, 'default_servings': 2,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Rice Batter', Decimal('300'), 'g'), ('Onion', Decimal('1'), 'pieces'), ('Green Chili', Decimal('1'), 'pieces'), ('Cumin', Decimal('1'), 'tsp'), ('Oil', Decimal('2'), 'tbsp')],
                'instructions': 'Cook a dosa, sprinkle onions, chili, and cumin, and fold once the edges crisp.'
            },
            {
                'name': 'Pesarattu', 'region': 'Andhra Pradesh', 'category': 'South Indian', 'is_vegetarian': True,
                'description': 'Green gram dosa that is rich in protein and popular in Andhra.',
                'preparation_time': 20, 'cooking_time': 15, 'default_servings': 2,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Green Gram', Decimal('250'), 'g'), ('Rice', Decimal('50'), 'g'), ('Ginger', Decimal('1'), 'pieces'), ('Green Chili', Decimal('2'), 'pieces'), ('Oil', Decimal('2'), 'tbsp')],
                'instructions': 'Soak and grind green gram with rice and ginger. Spread thin on a hot pan and cook crisp.'
            },
            {
                'name': 'Uttapam', 'region': 'Tamil Nadu', 'category': 'South Indian', 'is_vegetarian': True,
                'description': 'A thick dosa topped with vegetables and spices.',
                'preparation_time': 20, 'cooking_time': 20, 'default_servings': 2,
                'image': 'https://images.unsplash.com/photo-1547592166-23ac45744acd?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Rice Batter', Decimal('300'), 'g'), ('Tomato', Decimal('1'), 'pieces'), ('Onion', Decimal('1'), 'pieces'), ('Carrot', Decimal('50'), 'g'), ('Coriander', Decimal('10'), 'g'), ('Oil', Decimal('2'), 'tbsp')],
                'instructions': 'Spread dosa batter thick on a pan. Top with vegetables and cook gently until golden.'
            },
            {
                'name': 'Onion Uttapam', 'region': 'Tamil Nadu', 'category': 'South Indian', 'is_vegetarian': True,
                'description': 'Uttapam generously topped with onions and green chilies.',
                'preparation_time': 15, 'cooking_time': 15, 'default_servings': 2,
                'image': 'https://images.unsplash.com/photo-1547592166-23ac45744acd?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Dosa Batter', Decimal('300'), 'g'), ('Onion', Decimal('1'), 'pieces'), ('Green Chili', Decimal('1'), 'pieces'), ('Coconut Chutney', Decimal('50'), 'g'), ('Oil', Decimal('2'), 'tbsp')],
                'instructions': 'Pour thick batter on the pan, top with onions and chilies, and cook until crisp.'
            },
            {
                'name': 'Upma', 'region': 'South India', 'category': 'Breakfast', 'is_vegetarian': True,
                'description': 'Savory semolina porridge with mustard seeds, curry leaves, and vegetables.',
                'preparation_time': 10, 'cooking_time': 20, 'default_servings': 2,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Semolina', Decimal('200'), 'g'), ('Mustard Seeds', Decimal('1'), 'tsp'), ('Onion', Decimal('1'), 'pieces'), ('Carrot', Decimal('50'), 'g'), ('Peas', Decimal('50'), 'g'), ('Oil', Decimal('2'), 'tbsp')],
                'instructions': 'Roast semolina lightly, temper mustard, onion, and vegetables, add water, and cook until fluffy.'
            },
            {
                'name': 'Rava Upma', 'region': 'South India', 'category': 'Breakfast', 'is_vegetarian': True,
                'description': 'A classic semolina upma prepared with aromatic tempering.',
                'preparation_time': 10, 'cooking_time': 18, 'default_servings': 2,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Semolina', Decimal('200'), 'g'), ('Onion', Decimal('1'), 'pieces'), ('Mustard Seeds', Decimal('1'), 'tsp'), ('Curry Leaves', Decimal('10'), 'g'), ('Oil', Decimal('2'), 'tbsp')],
                'instructions': 'Roast semolina, temper with mustard and curry leaves, and steam with water and onion.'
            },
            {
                'name': 'Pongal', 'region': 'Tamil Nadu', 'category': 'South Indian', 'is_vegetarian': True,
                'description': 'A comforting rice and lentil dish topped with ghee and pepper.',
                'preparation_time': 10, 'cooking_time': 30, 'default_servings': 3,
                'image': 'https://images.unsplash.com/photo-1547592166-23ac45744acd?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Rice', Decimal('200'), 'g'), ('Moong Dal', Decimal('100'), 'g'), ('Ghee', Decimal('30'), 'g'), ('Black Pepper', Decimal('1'), 'tsp'), ('Cumin', Decimal('1'), 'tsp')],
                'instructions': 'Cook rice and moong dal together, then temper with ghee, pepper, and cumin before serving.'
            },
            {
                'name': 'Ven Pongal', 'region': 'Tamil Nadu', 'category': 'South Indian', 'is_vegetarian': True,
                'description': 'A savory, peppery version of pongal with ghee and cashews.',
                'preparation_time': 10, 'cooking_time': 25, 'default_servings': 3,
                'image': 'https://images.unsplash.com/photo-1547592166-23ac45744acd?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Rice', Decimal('200'), 'g'), ('Moong Dal', Decimal('100'), 'g'), ('Ghee', Decimal('30'), 'g'), ('Pepper', Decimal('1'), 'tsp'), ('Cashew', Decimal('20'), 'g')],
                'instructions': 'Cook rice and dal until soft. Temper with ghee, pepper, cumin, and cashews.'
            },
            {
                'name': 'Pulihora', 'region': 'Andhra Pradesh', 'category': 'South Indian', 'is_vegetarian': True,
                'description': 'Tangy tamarind rice with peanuts and curry leaves.',
                'preparation_time': 15, 'cooking_time': 20, 'default_servings': 3,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Rice', Decimal('300'), 'g'), ('Tamarind', Decimal('30'), 'g'), ('Peanuts', Decimal('20'), 'g'), ('Mustard Seeds', Decimal('1'), 'tsp'), ('Curry Leaves', Decimal('10'), 'g')],
                'instructions': 'Cook rice, prepare tamarind paste, and toss with tempering and peanuts before serving.'
            },
            {
                'name': 'Lemon Rice', 'region': 'South India', 'category': 'South Indian', 'is_vegetarian': True,
                'description': 'Tangy rice flavored with lemon, mustard seeds, and curry leaves.',
                'preparation_time': 15, 'cooking_time': 20, 'default_servings': 3,
                'image': 'https://images.unsplash.com/photo-1547592166-23ac45744acd?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Rice', Decimal('300'), 'g'), ('Lemon', Decimal('1'), 'pieces'), ('Mustard Seeds', Decimal('1'), 'tsp'), ('Curry Leaves', Decimal('10'), 'g'), ('Chana Dal', Decimal('20'), 'g')],
                'instructions': 'Cook rice and spread it slightly cool. Add tempering, lemon juice, and mix gently.'
            },
            {
                'name': 'Tomato Rice', 'region': 'South India', 'category': 'South Indian', 'is_vegetarian': True,
                'description': 'Spiced rice with tomatoes and roasted lentils.',
                'preparation_time': 15, 'cooking_time': 25, 'default_servings': 3,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Rice', Decimal('300'), 'g'), ('Tomato', Decimal('2'), 'pieces'), ('Onion', Decimal('1'), 'pieces'), ('Mustard Seeds', Decimal('1'), 'tsp'), ('Chana Dal', Decimal('20'), 'g')],
                'instructions': 'Cook tomato-onion masala, add rice, and toss with tempering until evenly coated.'
            },
            {
                'name': 'Coconut Rice', 'region': 'Kerala', 'category': 'South Indian', 'is_vegetarian': True,
                'description': 'Fragrant rice cooked with coconut and mild spices.',
                'preparation_time': 15, 'cooking_time': 20, 'default_servings': 3,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Rice', Decimal('300'), 'g'), ('Coconut', Decimal('100'), 'g'), ('Onion', Decimal('1'), 'pieces'), ('Curry Leaves', Decimal('10'), 'g'), ('Green Chili', Decimal('1'), 'pieces')],
                'instructions': 'Cook rice and toss with coconut paste, curry leaves, and tempered onion and chili.'
            },
            {
                'name': 'Curd Rice', 'region': 'South India', 'category': 'South Indian', 'is_vegetarian': True,
                'description': 'Cooling rice bowl with yogurt, tempering, and herbs.',
                'preparation_time': 10, 'cooking_time': 10, 'default_servings': 2,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Rice', Decimal('200'), 'g'), ('Yogurt', Decimal('200'), 'ml'), ('Mustard Seeds', Decimal('1'), 'tsp'), ('Curry Leaves', Decimal('10'), 'g'), ('Carrot', Decimal('50'), 'g')],
                'instructions': 'Mix cooked rice with yogurt. Season with mustards, curry leaves, and optional vegetables.'
            },
            {
                'name': 'Bisibele Bath', 'region': 'Karnataka', 'category': 'South Indian', 'is_vegetarian': True,
                'description': 'A spicy mixed lentil and vegetable rice preparation.',
                'preparation_time': 20, 'cooking_time': 35, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1589302168068-964664d93dc0?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Rice', Decimal('250'), 'g'), ('Toor Dal', Decimal('100'), 'g'), ('Carrot', Decimal('100'), 'g'), ('Beans', Decimal('100'), 'g'), ('Bisi Bele Bath Masala', Decimal('20'), 'g'), ('Ghee', Decimal('20'), 'g')],
                'instructions': 'Cook rice and dal together with vegetables and bisi bele bath masala until thick and aromatic.'
            },
            {
                'name': 'Vada', 'region': 'South India', 'category': 'Snacks', 'is_vegetarian': True,
                'description': 'Crispy savory fritters made from lentil batter.',
                'preparation_time': 20, 'cooking_time': 20, 'default_servings': 3,
                'image': 'https://images.unsplash.com/photo-1534939561126-855b8675edd7?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Urad Dal', Decimal('200'), 'g'), ('Green Chili', Decimal('1'), 'pieces'), ('Onion', Decimal('1'), 'pieces'), ('Oil', Decimal('200'), 'ml')],
                'instructions': 'Grind urad dal to a thick batter, shape into doughnuts, and deep fry until crisp.'
            },
            {
                'name': 'Medu Vada', 'region': 'Tamil Nadu', 'category': 'South Indian', 'is_vegetarian': True,
                'description': 'Classic crispy doughnut-shaped vada.',
                'preparation_time': 20, 'cooking_time': 20, 'default_servings': 3,
                'image': 'https://images.unsplash.com/photo-1534939561126-855b8675edd7?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Urad Dal', Decimal('200'), 'g'), ('Onion', Decimal('1'), 'pieces'), ('Black Pepper', Decimal('1'), 'tsp'), ('Oil', Decimal('200'), 'ml')],
                'instructions': 'Soak and grind urad dal, mix with spices, shape into rings, and deep fry.'
            },
            {
                'name': 'Sambar', 'region': 'Tamil Nadu', 'category': 'South Indian', 'is_vegetarian': True,
                'description': 'Spicy lentil stew cooked with vegetables and sambar powder.',
                'preparation_time': 15, 'cooking_time': 30, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1547592166-23ac45744acd?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Toor Dal', Decimal('150'), 'g'), ('Tamarind', Decimal('25'), 'g'), ('Drumstick', Decimal('100'), 'g'), ('Onion', Decimal('1'), 'pieces'), ('Sambar Powder', Decimal('20'), 'g')],
                'instructions': 'Cook dal and vegetables, add tamarind and sambar powder, simmer until thick and flavorful.'
            },
            {
                'name': 'Rasam', 'region': 'Tamil Nadu', 'category': 'South Indian', 'is_vegetarian': True,
                'description': 'Hot, tangy tamarind soup with pepper and cumin.',
                'preparation_time': 10, 'cooking_time': 20, 'default_servings': 3,
                'image': 'https://images.unsplash.com/photo-1547592166-23ac45744acd?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Tamarind', Decimal('25'), 'g'), ('Tomato', Decimal('1'), 'pieces'), ('Cumin', Decimal('1'), 'tsp'), ('Black Pepper', Decimal('1'), 'tsp'), ('Mustard Seeds', Decimal('1'), 'tsp')],
                'instructions': 'Boil tamarind and tomato, add ground spices, and simmer until fragrant and sour.'
            },
            {
                'name': 'Tomato Rasam', 'region': 'Tamil Nadu', 'category': 'South Indian', 'is_vegetarian': True,
                'description': 'A bright tomato-based Rasam recipe full of warmth and tang.',
                'preparation_time': 10, 'cooking_time': 20, 'default_servings': 3,
                'image': 'https://images.unsplash.com/photo-1547592166-23ac45744acd?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Tomato', Decimal('2'), 'pieces'), ('Tamarind', Decimal('20'), 'g'), ('Black Pepper', Decimal('1'), 'tsp'), ('Cumin', Decimal('1'), 'tsp'), ('Mustard Seeds', Decimal('1'), 'tsp')],
                'instructions': 'Cook tomatoes, tamarind, and spices together. Finish with a mustard tempering.'
            },
            {
                'name': 'Pepper Rasam', 'region': 'Tamil Nadu', 'category': 'South Indian', 'is_vegetarian': True,
                'description': 'A peppery, medicinal rasam ideal with rice.',
                'preparation_time': 10, 'cooking_time': 15, 'default_servings': 3,
                'image': 'https://images.unsplash.com/photo-1547592166-23ac45744acd?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Tamarind', Decimal('20'), 'g'), ('Black Pepper', Decimal('2'), 'tsp'), ('Cumin', Decimal('1'), 'tsp'), ('Tomato', Decimal('1'), 'pieces'), ('Garlic', Decimal('3'), 'cloves')],
                'instructions': 'Make a tamarind base, then season with pepper and cumin. Simmer and finish with garlic.'
            },
            {
                'name': 'Avial', 'region': 'Kerala', 'category': 'South Indian', 'is_vegetarian': True,
                'description': 'A mixed vegetable curry with yogurt and coconut.',
                'preparation_time': 20, 'cooking_time': 25, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Yam', Decimal('100'), 'g'), ('Carrot', Decimal('100'), 'g'), ('Beans', Decimal('100'), 'g'), ('Coconut', Decimal('100'), 'g'), ('Yogurt', Decimal('100'), 'ml')],
                'instructions': 'Cook vegetables until tender, then add coconut-yogurt paste and simmer gently.'
            },
            {
                'name': 'Appam', 'region': 'Kerala', 'category': 'South Indian', 'is_vegetarian': True,
                'description': 'Fermented rice pancakes with a soft center and crisp edges.',
                'preparation_time': 20, 'cooking_time': 25, 'default_servings': 3,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Rice', Decimal('250'), 'g'), ('Coconut', Decimal('50'), 'g'), ('Yeast', Decimal('1'), 'tsp'), ('Salt', Decimal('1'), 'tsp')],
                'instructions': 'Ferment rice batter with coconut and yeast. Pour in small circles and cook until set.'
            },
            {
                'name': 'Puttu', 'region': 'Kerala', 'category': 'South Indian', 'is_vegetarian': True,
                'description': 'Steamed cylindrical rice flour cake served with kadala curry.',
                'preparation_time': 15, 'cooking_time': 20, 'default_servings': 3,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Rice Flour', Decimal('200'), 'g'), ('Coconut', Decimal('50'), 'g'), ('Salt', Decimal('1'), 'tsp')],
                'instructions': 'Layer rice flour with coconut in a puttu vessel and steam until cooked.'
            },
            {
                'name': 'Idiyappam', 'region': 'Kerala', 'category': 'South Indian', 'is_vegetarian': True,
                'description': 'Fine rice noodle strands steamed and served with curry.',
                'preparation_time': 20, 'cooking_time': 20, 'default_servings': 3,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Rice Flour', Decimal('200'), 'g'), ('Water', Decimal('200'), 'ml'), ('Salt', Decimal('1'), 'tsp')],
                'instructions': 'Prepare rice flour dough, extrude noodles, and steam until soft.'
            },
            {
                'name': 'Kerala Parotta', 'region': 'Kerala', 'category': 'South Indian', 'is_vegetarian': True,
                'description': 'Layered flaky flatbread from Kerala.',
                'preparation_time': 30, 'cooking_time': 20, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1559847844-5315695dadae?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Maida', Decimal('250'), 'g'), ('Oil', Decimal('30'), 'ml'), ('Salt', Decimal('1'), 'tsp'), ('Water', Decimal('200'), 'ml')],
                'instructions': 'Knead dough with oil, layer it, and cook on a flat pan until flaky.'
            },
            {
                'name': 'Vegetable Stew', 'region': 'Kerala', 'category': 'South Indian', 'is_vegetarian': True,
                'description': 'A creamy coconut stew with vegetables and mild spices.',
                'preparation_time': 15, 'cooking_time': 25, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Coconut Milk', Decimal('250'), 'ml'), ('Potato', Decimal('150'), 'g'), ('Carrot', Decimal('100'), 'g'), ('Beans', Decimal('100'), 'g'), ('Onion', Decimal('1'), 'pieces')],
                'instructions': 'Cook vegetables with onion in coconut milk until soft and creamy.'
            },
            {
                'name': 'Hyderabadi Biryani', 'region': 'Telangana', 'category': 'Biryani', 'is_vegetarian': False,
                'description': 'Aromatic layered biryani with saffron, spices, and basmati rice.',
                'preparation_time': 30, 'cooking_time': 45, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Basmati Rice', Decimal('300'), 'g'), ('Chicken', Decimal('400'), 'g'), ('Yogurt', Decimal('200'), 'ml'), ('Saffron', Decimal('1'), 'tsp'), ('Onion', Decimal('2'), 'pieces')],
                'instructions': 'Marinate chicken, cook rice partially, layer with herbs and saffron, and dum cook until aromatic.'
            },
            {
                'name': 'Andhra Chicken Curry', 'region': 'Andhra Pradesh', 'category': 'Curries', 'is_vegetarian': False,
                'description': 'Fiery chicken curry with red chili, curry leaves, and a spicy masala.',
                'preparation_time': 20, 'cooking_time': 30, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Chicken', Decimal('400'), 'g'), ('Tomato', Decimal('2'), 'pieces'), ('Onion', Decimal('2'), 'pieces'), ('Red Chili', Decimal('2'), 'tsp'), ('Curry Leaves', Decimal('10'), 'g')],
                'instructions': 'Sauté onion and spices, add chicken and tomatoes, and cook until the gravy thickens and the chicken turns tender.'
            },
            {
                'name': 'Gongura Chicken', 'region': 'Andhra Pradesh', 'category': 'Curries', 'is_vegetarian': False,
                'description': 'Tangy chicken curry with gongura leaves and spices.',
                'preparation_time': 20, 'cooking_time': 30, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Chicken', Decimal('400'), 'g'), ('Gongura Leaves', Decimal('100'), 'g'), ('Onion', Decimal('1'), 'pieces'), ('Garlic', Decimal('5'), 'cloves'), ('Chili Powder', Decimal('2'), 'tsp')],
                'instructions': 'Cook the chicken with gongura, onion, and spices until the gravy becomes rich and tangy.'
            },
            {
                'name': 'Gongura Mutton', 'region': 'Andhra Pradesh', 'category': 'Curries', 'is_vegetarian': False,
                'description': 'Slow-cooked mutton with tangy gongura leaves.',
                'preparation_time': 25, 'cooking_time': 45, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1547592166-23ac45744acd?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Mutton', Decimal('500'), 'g'), ('Gongura Leaves', Decimal('100'), 'g'), ('Onion', Decimal('2'), 'pieces'), ('Garlic', Decimal('5'), 'cloves'), ('Coriander', Decimal('20'), 'g')],
                'instructions': 'Brown the mutton, then simmer with gongura and aromatic spices until tender.'
            },
            {
                'name': 'Chicken 65', 'region': 'Tamil Nadu', 'category': 'Snacks', 'is_vegetarian': False,
                'description': 'Spicy deep-fried chicken pieces, a popular South Indian snack.',
                'preparation_time': 25, 'cooking_time': 20, 'default_servings': 3,
                'image': 'https://images.unsplash.com/photo-1559847844-5315695dadae?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Chicken', Decimal('400'), 'g'), ('Yogurt', Decimal('100'), 'ml'), ('Red Chili Powder', Decimal('2'), 'tsp'), ('Ginger Garlic Paste', Decimal('20'), 'g'), ('Cornflour', Decimal('30'), 'g')],
                'instructions': 'Marinate chicken, coat in cornflour, and deep fry until crisp and golden.'
            },
            {
                'name': 'Andhra Chicken Fry', 'region': 'Andhra Pradesh', 'category': 'Snacks', 'is_vegetarian': False,
                'description': 'Crispy Andhra-style chicken fry with pepper and curry leaves.',
                'preparation_time': 20, 'cooking_time': 20, 'default_servings': 3,
                'image': 'https://images.unsplash.com/photo-1559847844-5315695dadae?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Chicken', Decimal('400'), 'g'), ('Red Chili Powder', Decimal('2'), 'tsp'), ('Black Pepper', Decimal('1'), 'tsp'), ('Curry Leaves', Decimal('10'), 'g'), ('Oil', Decimal('200'), 'ml')],
                'instructions': 'Marinate and stir-fry chicken with spices until crisp and aromatic.'
            },
            {
                'name': 'Kodi Vepudu', 'region': 'Andhra Pradesh', 'category': 'Curries', 'is_vegetarian': False,
                'description': 'Andhra-style spicy chicken dry fry.',
                'preparation_time': 20, 'cooking_time': 25, 'default_servings': 3,
                'image': 'https://images.unsplash.com/photo-1547592166-23ac45744acd?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Chicken', Decimal('400'), 'g'), ('Red Chili Powder', Decimal('2'), 'tsp'), ('Onion', Decimal('1'), 'pieces'), ('Ginger Garlic Paste', Decimal('20'), 'g'), ('Curry Leaves', Decimal('10'), 'g')],
                'instructions': 'Cook chicken with spices and onion until dry, fragrant, and coated well.'
            },
            {
                'name': 'Chepala Pulusu', 'region': 'Andhra Pradesh', 'category': 'Curries', 'is_vegetarian': False,
                'description': 'Tangy fish curry popular in Andhra cuisine.',
                'preparation_time': 20, 'cooking_time': 25, 'default_servings': 3,
                'image': 'https://images.unsplash.com/photo-1519708227418-c8fd9a32b7a2?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Fish', Decimal('400'), 'g'), ('Tamarind', Decimal('25'), 'g'), ('Tomato', Decimal('2'), 'pieces'), ('Mustard Seeds', Decimal('1'), 'tsp'), ('Red Chili Powder', Decimal('2'), 'tsp')],
                'instructions': 'Simmer fish with tamarind, tomato, and spices until the curry becomes flavorful and lightly thick.'
            },
            {
                'name': 'Royyala Iguru', 'region': 'Andhra Pradesh', 'category': 'Curries', 'is_vegetarian': False,
                'description': 'A spicy and savory shrimp curry from Andhra.',
                'preparation_time': 20, 'cooking_time': 25, 'default_servings': 3,
                'image': 'https://images.unsplash.com/photo-1519708227418-c8fd9a32b7a2?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Prawns', Decimal('400'), 'g'), ('Onion', Decimal('1'), 'pieces'), ('Tomato', Decimal('2'), 'pieces'), ('Ginger Garlic Paste', Decimal('20'), 'g'), ('Red Chili Powder', Decimal('2'), 'tsp')],
                'instructions': 'Cook prawns in onion-tomato masala until coated and aromatic.'
            },
            {
                'name': 'Pulusu', 'region': 'Andhra Pradesh', 'category': 'Curries', 'is_vegetarian': True,
                'description': 'A tangy stew made with vegetables and tamarind.',
                'preparation_time': 15, 'cooking_time': 25, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Tamarind', Decimal('25'), 'g'), ('Bottle Gourd', Decimal('200'), 'g'), ('Tomato', Decimal('2'), 'pieces'), ('Mustard Seeds', Decimal('1'), 'tsp'), ('Chili Powder', Decimal('2'), 'tsp')],
                'instructions': 'Cook vegetables in tamarind stock with tomato and spices until soupy and savory.'
            },
            {
                'name': 'Gutti Vankaya', 'region': 'Andhra Pradesh', 'category': 'Curries', 'is_vegetarian': True,
                'description': 'Stuffed eggplant curry known for its rich masala.',
                'preparation_time': 20, 'cooking_time': 35, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1547592166-23ac45744acd?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Eggplant', Decimal('300'), 'g'), ('Peanuts', Decimal('30'), 'g'), ('Sesame Seeds', Decimal('20'), 'g'), ('Onion', Decimal('1'), 'pieces'), ('Chili Powder', Decimal('2'), 'tsp')],
                'instructions': 'Stuff eggplants with masala, roast lightly, and simmer in gravy until tender.'
            },
            {
                'name': 'Mirchi Bajji', 'region': 'Andhra Pradesh', 'category': 'Snacks', 'is_vegetarian': True,
                'description': 'Crispy fried green chilies in gram flour batter.',
                'preparation_time': 15, 'cooking_time': 15, 'default_servings': 3,
                'image': 'https://images.unsplash.com/photo-1534939561126-855b8675edd7?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Green Chili', Decimal('6'), 'pieces'), ('Gram Flour', Decimal('200'), 'g'), ('Rice Flour', Decimal('50'), 'g'), ('Salt', Decimal('1'), 'tsp'), ('Oil', Decimal('200'), 'ml')],
                'instructions': 'Coat chilies in batter and deep fry until crisp and golden.'
            },
            {
                'name': 'Punugulu', 'region': 'Andhra Pradesh', 'category': 'Snacks', 'is_vegetarian': True,
                'description': 'Fried dumplings made from rice and lentil batter.',
                'preparation_time': 20, 'cooking_time': 15, 'default_servings': 3,
                'image': 'https://images.unsplash.com/photo-1534939561126-855b8675edd7?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Rice Flour', Decimal('200'), 'g'), ('Yogurt', Decimal('100'), 'ml'), ('Cumin', Decimal('1'), 'tsp'), ('Salt', Decimal('1'), 'tsp'), ('Oil', Decimal('200'), 'ml')],
                'instructions': 'Mix batter, shape into fritters, and deep fry until puffed and crisp.'
            },
            {
                'name': 'Bobbatlu', 'region': 'Andhra Pradesh', 'category': 'Desserts', 'is_vegetarian': True,
                'description': 'Sweet lentil-stuffed flatbread from Andhra.',
                'preparation_time': 30, 'cooking_time': 25, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Chana Dal', Decimal('200'), 'g'), ('Jaggery', Decimal('150'), 'g'), ('Wheat Flour', Decimal('200'), 'g'), ('Cardamom', Decimal('1'), 'tsp')],
                'instructions': 'Cook and sweeten chana dal, stuff into wheat dough, and roast till golden.'
            },
            {
                'name': 'Pootharekulu', 'region': 'Andhra Pradesh', 'category': 'Desserts', 'is_vegetarian': True,
                'description': 'Thin paper-like sweet sheets made with jaggery and rice wafers.',
                'preparation_time': 30, 'cooking_time': 20, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Rice Paper', Decimal('200'), 'g'), ('Jaggery', Decimal('150'), 'g'), ('Cashew', Decimal('30'), 'g'), ('Cardamom', Decimal('1'), 'tsp')],
                'instructions': 'Layer jaggery and nuts between thin rice wafers and fold into delicate sweets.'
            },
            {
                'name': 'Ariselu', 'region': 'Andhra Pradesh', 'category': 'Desserts', 'is_vegetarian': True,
                'description': 'A traditional jaggery sweet made with rice flour and sesame.',
                'preparation_time': 20, 'cooking_time': 25, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Rice Flour', Decimal('200'), 'g'), ('Jaggery', Decimal('150'), 'g'), ('Sesame Seeds', Decimal('20'), 'g'), ('Ghee', Decimal('30'), 'g')],
                'instructions': 'Mix rice flour and jaggery, form rings, and deep fry until golden.'
            },
            {
                'name': 'Mysore Pak', 'region': 'Karnataka', 'category': 'Desserts', 'is_vegetarian': True,
                'description': 'A rich, buttery gram flour sweet from Karnataka.',
                'preparation_time': 15, 'cooking_time': 25, 'default_servings': 6,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Gram Flour', Decimal('200'), 'g'), ('Sugar', Decimal('250'), 'g'), ('Ghee', Decimal('250'), 'g'), ('Cardamom', Decimal('1'), 'tsp')],
                'instructions': 'Roast gram flour, melt sugar syrup, combine with ghee, and set into a block.'
            },
            {
                'name': 'Dharwad Peda', 'region': 'Karnataka', 'category': 'Desserts', 'is_vegetarian': True,
                'description': 'Classic milk-based peda known from Dharwad.',
                'preparation_time': 20, 'cooking_time': 30, 'default_servings': 6,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Milk', Decimal('500'), 'ml'), ('Sugar', Decimal('200'), 'g'), ('Cardamom', Decimal('1'), 'tsp'), ('Saffron', Decimal('1'), 'tsp')],
                'instructions': 'Reduce milk to khoya, add sugar and cardamom, and shape into soft pedas.'
            },
            {
                'name': 'Butter Chicken', 'region': 'Punjab', 'category': 'North Indian', 'is_vegetarian': False,
                'description': 'Creamy tomato-based chicken curry famous across India.',
                'preparation_time': 25, 'cooking_time': 35, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Chicken', Decimal('500'), 'g'), ('Tomato', Decimal('3'), 'pieces'), ('Cream', Decimal('100'), 'ml'), ('Onion', Decimal('1'), 'pieces'), ('Butter', Decimal('30'), 'g')],
                'instructions': 'Marinate chicken, grill or pan-cook, then simmer in tomato-butter cream gravy until fragrant and rich.'
            },
            {
                'name': 'Chicken Tikka Masala', 'region': 'North India', 'category': 'North Indian', 'is_vegetarian': False,
                'description': 'Grilled chicken in a spicy tomato and cream masala.',
                'preparation_time': 30, 'cooking_time': 35, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1547592166-23ac45744acd?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Chicken', Decimal('500'), 'g'), ('Tomato', Decimal('3'), 'pieces'), ('Yogurt', Decimal('200'), 'ml'), ('Cream', Decimal('100'), 'ml'), ('Garam Masala', Decimal('1'), 'tsp')],
                'instructions': 'Marinate chicken with yogurt and spices, grill until charred, and finish in a tomato-cream sauce.'
            },
            {
                'name': 'Tandoori Chicken', 'region': 'Punjab', 'category': 'North Indian', 'is_vegetarian': False,
                'description': 'Yogurt-marinated chicken roasted in a tandoor or oven.',
                'preparation_time': 20, 'cooking_time': 30, 'default_servings': 3,
                'image': 'https://images.unsplash.com/photo-1559847844-5315695dadae?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Chicken', Decimal('500'), 'g'), ('Yogurt', Decimal('200'), 'ml'), ('Ginger Garlic Paste', Decimal('20'), 'g'), ('Lemon', Decimal('1'), 'pieces'), ('Red Chili Powder', Decimal('2'), 'tsp')],
                'instructions': 'Marinate chicken overnight, roast until charred, and serve with onion rings and lemon.'
            },
            {
                'name': 'Chicken Korma', 'region': 'North India', 'category': 'North Indian', 'is_vegetarian': False,
                'description': 'A mild, creamy chicken curry with nuts and aromatic spices.',
                'preparation_time': 25, 'cooking_time': 35, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1547592166-23ac45744acd?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Chicken', Decimal('500'), 'g'), ('Onion', Decimal('2'), 'pieces'), ('Cashew', Decimal('30'), 'g'), ('Yogurt', Decimal('100'), 'ml'), ('Garam Masala', Decimal('1'), 'tsp')],
                'instructions': 'Cook onion and spices, add chicken and yogurt, then finish with a cashew paste.'
            },
            {
                'name': 'Rogan Josh', 'region': 'Kashmir', 'category': 'North Indian', 'is_vegetarian': False,
                'description': 'A fragrant lamb curry with red chili and Kashmiri spices.',
                'preparation_time': 25, 'cooking_time': 45, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Mutton', Decimal('500'), 'g'), ('Yogurt', Decimal('200'), 'ml'), ('Onion', Decimal('2'), 'pieces'), ('Kashmiri Chili', Decimal('2'), 'tsp'), ('Ginger Garlic Paste', Decimal('20'), 'g')],
                'instructions': 'Cook onions and the masala, add mutton and yogurt, and slow-cook until tender.'
            },
            {
                'name': 'Mutton Curry', 'region': 'North India', 'category': 'North Indian', 'is_vegetarian': False,
                'description': 'Hearty mutton curry with onions, tomatoes, and warm spices.',
                'preparation_time': 25, 'cooking_time': 50, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1547592166-23ac45744acd?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Mutton', Decimal('500'), 'g'), ('Tomato', Decimal('3'), 'pieces'), ('Onion', Decimal('2'), 'pieces'), ('Ginger Garlic Paste', Decimal('20'), 'g'), ('Turmeric', Decimal('1'), 'tsp')],
                'instructions': 'Brown the meat, cook the masala, then simmer with tomatoes and water until tender.'
            },
            {
                'name': 'Dal Makhani', 'region': 'Punjab', 'category': 'North Indian', 'is_vegetarian': True,
                'description': 'Creamy black lentils simmered with butter and cream.',
                'preparation_time': 20, 'cooking_time': 45, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Black Lentils', Decimal('200'), 'g'), ('Kidney Beans', Decimal('100'), 'g'), ('Cream', Decimal('100'), 'ml'), ('Butter', Decimal('30'), 'g'), ('Onion', Decimal('1'), 'pieces')],
                'instructions': 'Slow-cook lentils until soft, then finish with butter, cream, and warm spices.'
            },
            {
                'name': 'Dal Tadka', 'region': 'India', 'category': 'North Indian', 'is_vegetarian': True,
                'description': 'Yellow lentils tempered with garlic, ginger, and spices.',
                'preparation_time': 15, 'cooking_time': 25, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Yellow Lentils', Decimal('200'), 'g'), ('Garlic', Decimal('5'), 'cloves'), ('Ginger', Decimal('1'), 'pieces'), ('Turmeric', Decimal('1'), 'tsp'), ('Cumin', Decimal('1'), 'tsp')],
                'instructions': 'Cook lentils until soft, then temper with garlic, ginger, and spices before serving.'
            },
            {
                'name': 'Dal Fry', 'region': 'North India', 'category': 'North Indian', 'is_vegetarian': True,
                'description': 'Simple, savory yellow lentils with a fragrant tempering.',
                'preparation_time': 15, 'cooking_time': 20, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Yellow Lentils', Decimal('200'), 'g'), ('Onion', Decimal('1'), 'pieces'), ('Garlic', Decimal('5'), 'cloves'), ('Mustard Seeds', Decimal('1'), 'tsp'), ('Tomato', Decimal('1'), 'pieces')],
                'instructions': 'Cook lentils, then finish with a tempering of onions, garlic, and mustard seeds.'
            },
            {
                'name': 'Rajma Masala', 'region': 'North India', 'category': 'North Indian', 'is_vegetarian': True,
                'description': 'Rich red kidney bean curry simmered with onion-tomato masala.',
                'preparation_time': 20, 'cooking_time': 35, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1547592166-23ac45744acd?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Kidney Beans', Decimal('250'), 'g'), ('Tomato', Decimal('2'), 'pieces'), ('Onion', Decimal('1'), 'pieces'), ('Ginger Garlic Paste', Decimal('20'), 'g'), ('Coriander', Decimal('20'), 'g')],
                'instructions': 'Cook beans until soft, then simmer with onion, tomato, and spices until thick.'
            },
            {
                'name': 'Chole', 'region': 'North India', 'category': 'North Indian', 'is_vegetarian': True,
                'description': 'Classic chickpea curry with a tangy, spicy tomato base.',
                'preparation_time': 20, 'cooking_time': 35, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Chickpeas', Decimal('250'), 'g'), ('Tomato', Decimal('2'), 'pieces'), ('Onion', Decimal('1'), 'pieces'), ('Garam Masala', Decimal('1'), 'tsp'), ('Aamchur', Decimal('1'), 'tsp')],
                'instructions': 'Cook chickpeas, then simmer with onion, tomato, and spices until layered and thick.'
            },
            {
                'name': 'Chana Masala', 'region': 'North India', 'category': 'North Indian', 'is_vegetarian': True,
                'description': 'Tangy and spicy chickpea curry served with bhature or rice.',
                'preparation_time': 20, 'cooking_time': 30, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Chickpeas', Decimal('250'), 'g'), ('Tomato', Decimal('2'), 'pieces'), ('Onion', Decimal('1'), 'pieces'), ('Cumin', Decimal('1'), 'tsp'), ('Chili Powder', Decimal('2'), 'tsp')],
                'instructions': 'Cook the curry base with tomato and spices, then add chickpeas and simmer.'
            },
            {
                'name': 'Aloo Gobi', 'region': 'North India', 'category': 'North Indian', 'is_vegetarian': True,
                'description': 'Potato and cauliflower sautéed with turmeric and cumin.',
                'preparation_time': 15, 'cooking_time': 25, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Potato', Decimal('250'), 'g'), ('Cauliflower', Decimal('250'), 'g'), ('Turmeric', Decimal('1'), 'tsp'), ('Cumin', Decimal('1'), 'tsp'), ('Onion', Decimal('1'), 'pieces')],
                'instructions': 'Temper cumin and onion, add vegetables, and cook until tender with spices.'
            },
            {
                'name': 'Aloo Jeera', 'region': 'North India', 'category': 'North Indian', 'is_vegetarian': True,
                'description': 'Cumin-spiced potato dish, simple and aromatic.',
                'preparation_time': 10, 'cooking_time': 20, 'default_servings': 3,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Potato', Decimal('300'), 'g'), ('Cumin', Decimal('2'), 'tsp'), ('Turmeric', Decimal('1'), 'tsp'), ('Ginger', Decimal('1'), 'pieces'), ('Oil', Decimal('2'), 'tbsp')],
                'instructions': 'Cook potatoes and temper with cumin and ginger until fragrant.'
            },
            {
                'name': 'Bhindi Masala', 'region': 'North India', 'category': 'North Indian', 'is_vegetarian': True,
                'description': 'Stir-fried okra with onions and bold Indian spices.',
                'preparation_time': 15, 'cooking_time': 20, 'default_servings': 3,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Okra', Decimal('300'), 'g'), ('Onion', Decimal('1'), 'pieces'), ('Turmeric', Decimal('1'), 'tsp'), ('Coriander', Decimal('1'), 'tsp'), ('Oil', Decimal('2'), 'tbsp')],
                'instructions': 'Cook okra until tender and slightly crisp, then add onion and spices.'
            },
            {
                'name': 'Baingan Bharta', 'region': 'North India', 'category': 'North Indian', 'is_vegetarian': True,
                'description': 'Smoky roasted eggplant mash cooked with onion and spices.',
                'preparation_time': 20, 'cooking_time': 30, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Eggplant', Decimal('300'), 'g'), ('Tomato', Decimal('2'), 'pieces'), ('Onion', Decimal('1'), 'pieces'), ('Garlic', Decimal('5'), 'cloves'), ('Ginger', Decimal('1'), 'pieces')],
                'instructions': 'Roast eggplant until smoky, mash it, and cook with onion and tomato masala.'
            },
            {
                'name': 'Palak Paneer', 'region': 'North India', 'category': 'North Indian', 'is_vegetarian': True,
                'description': 'Paneer cubes in a creamy spinach gravy.',
                'preparation_time': 20, 'cooking_time': 25, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Spinach', Decimal('300'), 'g'), ('Paneer', Decimal('300'), 'g'), ('Onion', Decimal('1'), 'pieces'), ('Cream', Decimal('50'), 'ml'), ('Ginger Garlic Paste', Decimal('20'), 'g')],
                'instructions': 'Blanch spinach, blend into a paste, and cook with paneer and a gentle masala.'
            },
            {
                'name': 'Paneer Butter Masala', 'region': 'North India', 'category': 'North Indian', 'is_vegetarian': True,
                'description': 'Soft paneer cooked in a rich tomato-butter gravy.',
                'preparation_time': 20, 'cooking_time': 25, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1603894584373-5ac82b2ae398?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Paneer', Decimal('300'), 'g'), ('Tomato', Decimal('3'), 'pieces'), ('Butter', Decimal('40'), 'g'), ('Cream', Decimal('80'), 'ml'), ('Onion', Decimal('1'), 'pieces')],
                'instructions': 'Cook onion and tomatoes to a smooth curry, add paneer, butter, and cream, then simmer gently.'
            },
            {
                'name': 'Kadai Paneer', 'region': 'North India', 'category': 'North Indian', 'is_vegetarian': True,
                'description': 'Paneer tossed in a kadai masala with bell peppers and onions.',
                'preparation_time': 20, 'cooking_time': 25, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Paneer', Decimal('300'), 'g'), ('Bell Pepper', Decimal('1'), 'pieces'), ('Onion', Decimal('1'), 'pieces'), ('Tomato', Decimal('1'), 'pieces'), ('Kadai Masala', Decimal('20'), 'g')],
                'instructions': 'Sauté onion, peppers, and spices, add paneer and tomato, and finish in a kadai masala.'
            },
            {
                'name': 'Shahi Paneer', 'region': 'North India', 'category': 'North Indian', 'is_vegetarian': True,
                'description': 'A royal paneer curry with nuts, cream, and aromatic spices.',
                'preparation_time': 25, 'cooking_time': 30, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Paneer', Decimal('300'), 'g'), ('Cashew', Decimal('30'), 'g'), ('Cream', Decimal('100'), 'ml'), ('Onion', Decimal('1'), 'pieces'), ('Garam Masala', Decimal('1'), 'tsp')],
                'instructions': 'Blend cashew into a paste, cook with onion and cream, then add paneer and finish with spices.'
            },
            {
                'name': 'Matar Paneer', 'region': 'North India', 'category': 'North Indian', 'is_vegetarian': True,
                'description': 'Paneer and green peas in a comforting tomato-onion curry.',
                'preparation_time': 20, 'cooking_time': 25, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Paneer', Decimal('300'), 'g'), ('Peas', Decimal('100'), 'g'), ('Tomato', Decimal('2'), 'pieces'), ('Onion', Decimal('1'), 'pieces'), ('Garam Masala', Decimal('1'), 'tsp')],
                'instructions': 'Sauté onion and tomato, then add peas, paneer, and garam masala.'
            },
            {
                'name': 'Malai Kofta', 'region': 'North India', 'category': 'North Indian', 'is_vegetarian': True,
                'description': 'Crispy paneer and potato dumplings in a rich creamy gravy.',
                'preparation_time': 30, 'cooking_time': 40, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Paneer', Decimal('200'), 'g'), ('Potato', Decimal('200'), 'g'), ('Cashew', Decimal('30'), 'g'), ('Cream', Decimal('100'), 'ml'), ('Tomato', Decimal('2'), 'pieces')],
                'instructions': 'Mix kofta ingredients, deep fry, and serve in a smooth creamy tomato gravy.'
            },
            {
                'name': 'Navratan Korma', 'region': 'North India', 'category': 'North Indian', 'is_vegetarian': True,
                'description': 'A rich mixed-vegetable curry with nuts and cream.',
                'preparation_time': 25, 'cooking_time': 35, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Paneer', Decimal('200'), 'g'), ('Peas', Decimal('100'), 'g'), ('Carrot', Decimal('100'), 'g'), ('Cashew', Decimal('30'), 'g'), ('Cream', Decimal('100'), 'ml')],
                'instructions': 'Cook the vegetables in a creamy gravy, then finish with nuts and aromatic spices.'
            },
            {
                'name': 'Dum Aloo', 'region': 'Kashmir', 'category': 'North Indian', 'is_vegetarian': True,
                'description': 'Small potatoes cooked in a rich yogurt and spice gravy.',
                'preparation_time': 20, 'cooking_time': 30, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Potato', Decimal('300'), 'g'), ('Yogurt', Decimal('200'), 'ml'), ('Onion', Decimal('1'), 'pieces'), ('Ginger Garlic Paste', Decimal('20'), 'g'), ('Turmeric', Decimal('1'), 'tsp')],
                'instructions': 'Fry potatoes lightly, then cook them slowly in a yogurt-based gravy with spices.'
            },
            {
                'name': 'Kadhi Pakora', 'region': 'North India', 'category': 'North Indian', 'is_vegetarian': True,
                'description': 'Gram flour curry with fried fritters and a tangy buttermilk base.',
                'preparation_time': 20, 'cooking_time': 30, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Gram Flour', Decimal('150'), 'g'), ('Yogurt', Decimal('250'), 'ml'), ('Onion', Decimal('1'), 'pieces'), ('Turmeric', Decimal('1'), 'tsp'), ('Cumin', Decimal('1'), 'tsp')],
                'instructions': 'Cook the gram flour and yogurt curry, add pakoras, and simmer gently.'
            },
            {
                'name': 'Punjabi Chole', 'region': 'Punjab', 'category': 'North Indian', 'is_vegetarian': True,
                'description': 'A popular chickpea curry served with bhature and onions.',
                'preparation_time': 20, 'cooking_time': 35, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Chickpeas', Decimal('250'), 'g'), ('Tomato', Decimal('2'), 'pieces'), ('Onion', Decimal('1'), 'pieces'), ('Chili Powder', Decimal('2'), 'tsp'), ('Garam Masala', Decimal('1'), 'tsp')],
                'instructions': 'Cook chickpeas with a tangy masala until the curry becomes thick and aromatic.'
            },
            {
                'name': 'Roti', 'region': 'India', 'category': 'Breads', 'is_vegetarian': True,
                'description': 'Everyday whole wheat flatbread made with atta and water.',
                'preparation_time': 15, 'cooking_time': 15, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1559847844-5315695dadae?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Wheat Flour', Decimal('200'), 'g'), ('Water', Decimal('120'), 'ml'), ('Salt', Decimal('1'), 'tsp'), ('Oil', Decimal('20'), 'ml')],
                'instructions': 'Knead the flour into a soft dough, roll into circles, and cook on a tawa.'
            },
            {
                'name': 'Chapati', 'region': 'India', 'category': 'Breads', 'is_vegetarian': True,
                'description': 'Simple whole wheat flatbread with a soft, fluffy texture.',
                'preparation_time': 15, 'cooking_time': 15, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1559847844-5315695dadae?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Wheat Flour', Decimal('200'), 'g'), ('Water', Decimal('120'), 'ml'), ('Oil', Decimal('10'), 'ml')],
                'instructions': 'Roll small balls of dough, flatten, and cook quickly on both sides.'
            },
            {
                'name': 'Naan', 'region': 'North India', 'category': 'Breads', 'is_vegetarian': True,
                'description': 'Soft leavened flatbread cooked in a tandoor or skillet.',
                'preparation_time': 30, 'cooking_time': 20, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1559847844-5315695dadae?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Maida', Decimal('250'), 'g'), ('Yeast', Decimal('1'), 'tsp'), ('Yogurt', Decimal('50'), 'ml'), ('Water', Decimal('150'), 'ml')],
                'instructions': 'Prepare the dough, let it rise, shape into naans, and cook until puffed.'
            },
            {
                'name': 'Butter Naan', 'region': 'North India', 'category': 'Breads', 'is_vegetarian': True,
                'description': 'Soft naan brushed with butter and served hot.',
                'preparation_time': 30, 'cooking_time': 20, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1559847844-5315695dadae?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Maida', Decimal('250'), 'g'), ('Yeast', Decimal('1'), 'tsp'), ('Butter', Decimal('30'), 'g'), ('Yogurt', Decimal('50'), 'ml')],
                'instructions': 'Cook naan as usual and brush generously with melted butter before serving.'
            },
            {
                'name': 'Garlic Naan', 'region': 'North India', 'category': 'Breads', 'is_vegetarian': True,
                'description': 'Naan topped with garlic and herbs.',
                'preparation_time': 30, 'cooking_time': 20, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1559847844-5315695dadae?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Maida', Decimal('250'), 'g'), ('Garlic', Decimal('10'), 'cloves'), ('Butter', Decimal('30'), 'g'), ('Coriander', Decimal('10'), 'g')],
                'instructions': 'Prepare naan, top with garlic and coriander, and cook until soft and fragrant.'
            },
            {
                'name': 'Tandoori Roti', 'region': 'North India', 'category': 'Breads', 'is_vegetarian': True,
                'description': 'Whole wheat roti cooked in a tandoor for a smoky finish.',
                'preparation_time': 20, 'cooking_time': 15, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1559847844-5315695dadae?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Whole Wheat Flour', Decimal('200'), 'g'), ('Water', Decimal('120'), 'ml'), ('Ghee', Decimal('20'), 'g')],
                'instructions': 'Prepare dough and cook the roti in a hot tandoor or skillet.'
            },
            {
                'name': 'Kulcha', 'region': 'North India', 'category': 'Breads', 'is_vegetarian': True,
                'description': 'Soft stuffed flatbread from the North Indian plains.',
                'preparation_time': 25, 'cooking_time': 20, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1559847844-5315695dadae?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Maida', Decimal('250'), 'g'), ('Potato', Decimal('100'), 'g'), ('Onion', Decimal('1'), 'pieces'), ('Coriander', Decimal('10'), 'g')],
                'instructions': 'Prepare a dough and stuff it with spiced potato-onion filling before cooking.'
            },
            {
                'name': 'Amritsari Kulcha', 'region': 'Punjab', 'category': 'Breads', 'is_vegetarian': True,
                'description': 'Stuffed kulcha from Amritsar, often served with chole.',
                'preparation_time': 25, 'cooking_time': 20, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1559847844-5315695dadae?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Maida', Decimal('250'), 'g'), ('Potato', Decimal('150'), 'g'), ('Onion', Decimal('1'), 'pieces'), ('Coriander', Decimal('10'), 'g'), ('Aamchur', Decimal('1'), 'tsp')],
                'instructions': 'Stuff the kulcha with a spiced filling and cook golden on a skillet.'
            },
            {
                'name': 'Poori', 'region': 'North India', 'category': 'Breads', 'is_vegetarian': True,
                'description': 'Deep-fried puffed bread served with potatoes or curries.',
                'preparation_time': 20, 'cooking_time': 15, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1559847844-5315695dadae?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Wheat Flour', Decimal('200'), 'g'), ('Water', Decimal('100'), 'ml'), ('Oil', Decimal('200'), 'ml')],
                'instructions': 'Roll dough into rounds and deep fry until puffed and golden.'
            },
            {
                'name': 'Bhatura', 'region': 'North India', 'category': 'Breads', 'is_vegetarian': True,
                'description': 'Leavened deep-fried bread paired with chole.',
                'preparation_time': 20, 'cooking_time': 15, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1559847844-5315695dadae?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Maida', Decimal('250'), 'g'), ('Yeast', Decimal('1'), 'tsp'), ('Yogurt', Decimal('50'), 'ml'), ('Oil', Decimal('200'), 'ml')],
                'instructions': 'Ferment the dough, roll into discs, and deep fry till puffed.'
            },
            {
                'name': 'Aloo Paratha', 'region': 'North India', 'category': 'Breads', 'is_vegetarian': True,
                'description': 'Stuffed flatbread with spiced potato filling.',
                'preparation_time': 20, 'cooking_time': 20, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1559847844-5315695dadae?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Wheat Flour', Decimal('200'), 'g'), ('Potato', Decimal('200'), 'g'), ('Onion', Decimal('1'), 'pieces'), ('Garam Masala', Decimal('1'), 'tsp')],
                'instructions': 'Stuff paratha with spiced potato filling and cook on both sides with ghee.'
            },
            {
                'name': 'Gobi Paratha', 'region': 'North India', 'category': 'Breads', 'is_vegetarian': True,
                'description': 'Stuffed flatbread with a savory cauliflower filling.',
                'preparation_time': 20, 'cooking_time': 20, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1559847844-5315695dadae?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Wheat Flour', Decimal('200'), 'g'), ('Cauliflower', Decimal('200'), 'g'), ('Onion', Decimal('1'), 'pieces'), ('Garam Masala', Decimal('1'), 'tsp')],
                'instructions': 'Prepare cauliflower stuffing, roll it into dough, and cook until golden.'
            },
            {
                'name': 'Paneer Paratha', 'region': 'North India', 'category': 'Breads', 'is_vegetarian': True,
                'description': 'Paratha stuffed with crumbly paneer and spices.',
                'preparation_time': 20, 'cooking_time': 20, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1559847844-5315695dadae?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Wheat Flour', Decimal('200'), 'g'), ('Paneer', Decimal('200'), 'g'), ('Onion', Decimal('1'), 'pieces'), ('Coriander', Decimal('10'), 'g')],
                'instructions': 'Stuff the dough with paneer masala and cook on a griddle with ghee.'
            },
            {
                'name': 'Methi Paratha', 'region': 'North India', 'category': 'Breads', 'is_vegetarian': True,
                'description': 'Flatbread stuffed with fresh fenugreek leaves.',
                'preparation_time': 20, 'cooking_time': 20, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1559847844-5315695dadae?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Wheat Flour', Decimal('200'), 'g'), ('Methi Leaves', Decimal('100'), 'g'), ('Cumin', Decimal('1'), 'tsp'), ('Ghee', Decimal('20'), 'g')],
                'instructions': 'Mix fenugreek into the dough and cook on a hot tava with ghee.'
            },
            {
                'name': 'Laccha Paratha', 'region': 'North India', 'category': 'Breads', 'is_vegetarian': True,
                'description': 'Multi-layered flatbread with a crisp texture.',
                'preparation_time': 20, 'cooking_time': 20, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1559847844-5315695dadae?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Wheat Flour', Decimal('200'), 'g'), ('Oil', Decimal('30'), 'ml'), ('Water', Decimal('120'), 'ml'), ('Salt', Decimal('1'), 'tsp')],
                'instructions': 'Roll the dough into layers, pleat it, and cook on a skillet with ghee.'
            },
            {
                'name': 'Hyderabadi Chicken Biryani', 'region': 'Telangana', 'category': 'Biryani', 'is_vegetarian': False,
                'description': 'Fortified biryani layered with saffron rice and spice-marinated chicken.',
                'preparation_time': 30, 'cooking_time': 45, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1547592166-23ac45744acd?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Basmati Rice', Decimal('300'), 'g'), ('Chicken', Decimal('500'), 'g'), ('Yogurt', Decimal('200'), 'ml'), ('Saffron', Decimal('1'), 'tsp'), ('Onion', Decimal('2'), 'pieces')],
                'instructions': 'Layer marinated chicken and partially cooked rice, then dum cook with saffron and herbs.'
            },
            {
                'name': 'Hyderabadi Mutton Biryani', 'region': 'Telangana', 'category': 'Biryani', 'is_vegetarian': False,
                'description': 'Rich mutton biryani with long-grain rice and fragrant spices.',
                'preparation_time': 30, 'cooking_time': 60, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1547592166-23ac45744acd?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Basmati Rice', Decimal('300'), 'g'), ('Mutton', Decimal('500'), 'g'), ('Yogurt', Decimal('200'), 'ml'), ('Onion', Decimal('2'), 'pieces'), ('Saffron', Decimal('1'), 'tsp')],
                'instructions': 'Marinate mutton, arrange with rice in layers, and cook on dum until aromatic.'
            },
            {
                'name': 'Vegetable Biryani', 'region': 'India', 'category': 'Biryani', 'is_vegetarian': True,
                'description': 'Colorful vegetable biryani with basmati rice and spices.',
                'preparation_time': 25, 'cooking_time': 35, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1547592166-23ac45744acd?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Basmati Rice', Decimal('300'), 'g'), ('Potato', Decimal('200'), 'g'), ('Carrot', Decimal('100'), 'g'), ('Peas', Decimal('100'), 'g'), ('Onion', Decimal('1'), 'pieces')],
                'instructions': 'Cook the vegetables with spices, layer with rice, and steam until fragrant.'
            },
            {
                'name': 'Egg Biryani', 'region': 'India', 'category': 'Biryani', 'is_vegetarian': False,
                'description': 'Aromatic biryani with eggs and a masala finish.',
                'preparation_time': 25, 'cooking_time': 35, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1547592166-23ac45744acd?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Basmati Rice', Decimal('300'), 'g'), ('Egg', Decimal('4'), 'pieces'), ('Onion', Decimal('1'), 'pieces'), ('Tomato', Decimal('1'), 'pieces'), ('Ginger Garlic Paste', Decimal('20'), 'g')],
                'instructions': 'Cook eggs with masala, layer with rice, and steam until fully aromatic.'
            },
            {
                'name': 'Paneer Biryani', 'region': 'India', 'category': 'Biryani', 'is_vegetarian': True,
                'description': 'Paneer layered with basmati rice and aromatic biryani masala.',
                'preparation_time': 25, 'cooking_time': 35, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1547592166-23ac45744acd?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Basmati Rice', Decimal('300'), 'g'), ('Paneer', Decimal('300'), 'g'), ('Onion', Decimal('1'), 'pieces'), ('Tomato', Decimal('1'), 'pieces'), ('Biryani Masala', Decimal('20'), 'g')],
                'instructions': 'Sauté paneer and masala, layer with rice, and steam on low heat.'
            },
            {
                'name': 'Kolkata Biryani', 'region': 'West Bengal', 'category': 'Biryani', 'is_vegetarian': False,
                'description': 'A lighter biryani with potatoes, aromatic spices, and meat.',
                'preparation_time': 30, 'cooking_time': 45, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1547592166-23ac45744acd?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Basmati Rice', Decimal('300'), 'g'), ('Chicken', Decimal('500'), 'g'), ('Potato', Decimal('200'), 'g'), ('Onion', Decimal('2'), 'pieces'), ('Rose Water', Decimal('10'), 'ml')],
                'instructions': 'Layer cooked rice, potatoes, and chicken, then steam with spices and rose water.'
            },
            {
                'name': 'Lucknowi Biryani', 'region': 'Uttar Pradesh', 'category': 'Biryani', 'is_vegetarian': False,
                'description': 'Awadhi biryani with subtle aromas and layered rice.',
                'preparation_time': 30, 'cooking_time': 45, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1547592166-23ac45744acd?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Basmati Rice', Decimal('300'), 'g'), ('Mutton', Decimal('500'), 'g'), ('Yogurt', Decimal('200'), 'ml'), ('Saffron', Decimal('1'), 'tsp'), ('Onion', Decimal('2'), 'pieces')],
                'instructions': 'Marinate and layer the meat and rice, then cook gently on dum.'
            },
            {
                'name': 'Thalassery Biryani', 'region': 'Kerala', 'category': 'Biryani', 'is_vegetarian': False,
                'description': 'Kerala-style biryani made with short-grain rice and rich spices.',
                'preparation_time': 30, 'cooking_time': 45, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1547592166-23ac45744acd?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Jeerakasala Rice', Decimal('300'), 'g'), ('Chicken', Decimal('500'), 'g'), ('Onion', Decimal('2'), 'pieces'), ('Ginger Garlic Paste', Decimal('20'), 'g'), ('Saffron', Decimal('1'), 'tsp')],
                'instructions': 'Cook the rice and chicken separately, then layer and steam with spices.'
            },
            {
                'name': 'Ambur Biryani', 'region': 'Tamil Nadu', 'category': 'Biryani', 'is_vegetarian': False,
                'description': 'A famous Tamil Nadu biryani with a robust spice profile.',
                'preparation_time': 30, 'cooking_time': 45, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1547592166-23ac45744acd?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Basmati Rice', Decimal('300'), 'g'), ('Chicken', Decimal('500'), 'g'), ('Onion', Decimal('2'), 'pieces'), ('Yogurt', Decimal('200'), 'ml'), ('Garam Masala', Decimal('1'), 'tsp')],
                'instructions': 'Cook the chicken masala and rice separately, then layer and steam together.'
            },
            {
                'name': 'Dindigul Biryani', 'region': 'Tamil Nadu', 'category': 'Biryani', 'is_vegetarian': False,
                'description': 'A flavorful biryani with a distinctive seeraga samba rice profile.',
                'preparation_time': 30, 'cooking_time': 45, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1547592166-23ac45744acd?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Seeraga Samba Rice', Decimal('300'), 'g'), ('Chicken', Decimal('500'), 'g'), ('Onion', Decimal('2'), 'pieces'), ('Cumin', Decimal('1'), 'tsp'), ('Saffron', Decimal('1'), 'tsp')],
                'instructions': 'Layer the marinated chicken and rice, then cook until the flavors are fully melded.'
            },
            {
                'name': 'Donne Biryani', 'region': 'Karnataka', 'category': 'Biryani', 'is_vegetarian': False,
                'description': 'A rich Karnataka-style biryani with generous spice and aroma.',
                'preparation_time': 30, 'cooking_time': 45, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1547592166-23ac45744acd?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Basmati Rice', Decimal('300'), 'g'), ('Chicken', Decimal('500'), 'g'), ('Onion', Decimal('2'), 'pieces'), ('Yogurt', Decimal('200'), 'ml'), ('Garam Masala', Decimal('1'), 'tsp')],
                'instructions': 'Cook chicken with spices, layer with rice, and steam until fragrant.'
            },
            {
                'name': 'Chicken Pulao', 'region': 'North India', 'category': 'Rice', 'is_vegetarian': False,
                'description': 'A straightforward, savory chicken rice cooked with whole spices.',
                'preparation_time': 20, 'cooking_time': 30, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1547592166-23ac45744acd?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Basmati Rice', Decimal('300'), 'g'), ('Chicken', Decimal('400'), 'g'), ('Onion', Decimal('1'), 'pieces'), ('Cloves', Decimal('2'), 'pieces'), ('Cardamom', Decimal('1'), 'tsp')],
                'instructions': 'Cook the rice with spices and chicken until it absorbs the aromatic flavors.'
            },
            {
                'name': 'Mutton Pulao', 'region': 'North India', 'category': 'Rice', 'is_vegetarian': False,
                'description': 'Mildly spiced rice with mutton pieces.',
                'preparation_time': 25, 'cooking_time': 45, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1547592166-23ac45744acd?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Basmati Rice', Decimal('300'), 'g'), ('Mutton', Decimal('500'), 'g'), ('Onion', Decimal('1'), 'pieces'), ('Cumin', Decimal('1'), 'tsp'), ('Cardamom', Decimal('1'), 'tsp')],
                'instructions': 'Cook the mutton with spices, mix with rice, and simmer gently.'
            },
            {
                'name': 'Vegetable Pulao', 'region': 'India', 'category': 'Rice', 'is_vegetarian': True,
                'description': 'A light rice dish flavored with vegetables and whole spices.',
                'preparation_time': 20, 'cooking_time': 25, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1547592166-23ac45744acd?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Basmati Rice', Decimal('300'), 'g'), ('Carrot', Decimal('100'), 'g'), ('Peas', Decimal('100'), 'g'), ('Onion', Decimal('1'), 'pieces'), ('Cumin', Decimal('1'), 'tsp')],
                'instructions': 'Cook the vegetables with spices and fold into fluffy rice.'
            },
            {
                'name': 'Peas Pulao', 'region': 'North India', 'category': 'Rice', 'is_vegetarian': True,
                'description': 'Fragrant pulao with peas and mild spices.',
                'preparation_time': 15, 'cooking_time': 25, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1547592166-23ac45744acd?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Basmati Rice', Decimal('300'), 'g'), ('Peas', Decimal('100'), 'g'), ('Onion', Decimal('1'), 'pieces'), ('Cardamom', Decimal('1'), 'tsp'), ('Cloves', Decimal('2'), 'pieces')],
                'instructions': 'Cook rice with peas and whole spices until perfumed and fluffy.'
            },
            {
                'name': 'Jeera Rice', 'region': 'India', 'category': 'Rice', 'is_vegetarian': True,
                'description': 'Fragrant rice cooked with cumin seeds.',
                'preparation_time': 10, 'cooking_time': 20, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1547592166-23ac45744acd?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Rice', Decimal('300'), 'g'), ('Cumin', Decimal('2'), 'tsp'), ('Ghee', Decimal('20'), 'g'), ('Salt', Decimal('1'), 'tsp')],
                'instructions': 'Temper cumin seeds in ghee, add rice, and cook until fluffy.'
            },
            {
                'name': 'Ghee Rice', 'region': 'South India', 'category': 'Rice', 'is_vegetarian': True,
                'description': 'Rice cooked with ghee and whole spices for a rich aroma.',
                'preparation_time': 10, 'cooking_time': 20, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1547592166-23ac45744acd?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Rice', Decimal('300'), 'g'), ('Ghee', Decimal('30'), 'g'), ('Cumin', Decimal('1'), 'tsp'), ('Salt', Decimal('1'), 'tsp')],
                'instructions': 'Cook rice in ghee with spices until aromatic and fluffy.'
            },
            {
                'name': 'Fried Rice', 'region': 'India', 'category': 'Quick Meals', 'is_vegetarian': True,
                'description': 'A quick day-old rice stir-fry with vegetables and sauces.',
                'preparation_time': 15, 'cooking_time': 20, 'default_servings': 3,
                'image': 'https://images.unsplash.com/photo-1512058564366-18510be2db19?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Rice', Decimal('300'), 'g'), ('Carrot', Decimal('100'), 'g'), ('Beans', Decimal('100'), 'g'), ('Onion', Decimal('1'), 'pieces'), ('Soy Sauce', Decimal('10'), 'ml')],
                'instructions': 'Stir-fry vegetables, toss in rice and sauce, and cook until heated.'
            },
            {
                'name': 'Macher Jhol', 'region': 'West Bengal', 'category': 'Bengali', 'is_vegetarian': False,
                'description': 'A light Bengali fish curry with mustard and turmeric.',
                'preparation_time': 15, 'cooking_time': 25, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1519708227418-c8fd9a32b7a2?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Fish', Decimal('400'), 'g'), ('Potato', Decimal('200'), 'g'), ('Turmeric', Decimal('1'), 'tsp'), ('Mustard Seeds', Decimal('1'), 'tsp'), ('Tomato', Decimal('1'), 'pieces')],
                'instructions': 'Cook fish in a light spiced gravy with potatoes, turmeric, and mustard.'
            },
            {
                'name': 'Shorshe Ilish', 'region': 'West Bengal', 'category': 'Bengali', 'is_vegetarian': False,
                'description': 'Hilsa fish in mustard gravy, a Bengali classic.',
                'preparation_time': 20, 'cooking_time': 25, 'default_servings': 3,
                'image': 'https://images.unsplash.com/photo-1519708227418-c8fd9a32b7a2?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Hilsa Fish', Decimal('400'), 'g'), ('Mustard Paste', Decimal('20'), 'g'), ('Green Chili', Decimal('2'), 'pieces'), ('Turmeric', Decimal('1'), 'tsp')],
                'instructions': 'Cook the fish gently in mustard paste and green chilies until aromatic.'
            },
            {
                'name': 'Kosha Mangsho', 'region': 'West Bengal', 'category': 'Bengali', 'is_vegetarian': False,
                'description': 'Slow-cooked mutton curry with potatoes and warm spices.',
                'preparation_time': 25, 'cooking_time': 60, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1547592166-23ac45744acd?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Mutton', Decimal('500'), 'g'), ('Potato', Decimal('200'), 'g'), ('Onion', Decimal('2'), 'pieces'), ('Ginger Garlic Paste', Decimal('25'), 'g'), ('Garam Masala', Decimal('1'), 'tsp')],
                'instructions': 'Slow-cook mutton and potatoes with aromatic masala until thick and rich.'
            },
            {
                'name': 'Aloo Posto', 'region': 'West Bengal', 'category': 'Bengali', 'is_vegetarian': True,
                'description': 'Potatoes cooked with poppy seeds and mild spices.',
                'preparation_time': 15, 'cooking_time': 20, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Potato', Decimal('300'), 'g'), ('Poppy Seeds', Decimal('30'), 'g'), ('Green Chili', Decimal('2'), 'pieces'), ('Mustard Oil', Decimal('30'), 'ml')],
                'instructions': 'Grind poppy seeds into a paste, simmer with potatoes, and finish with mustard oil.'
            },
            {
                'name': 'Chingri Malai Curry', 'region': 'West Bengal', 'category': 'Bengali', 'is_vegetarian': False,
                'description': 'Creamy prawn curry made with coconut and subtle spices.',
                'preparation_time': 20, 'cooking_time': 25, 'default_servings': 3,
                'image': 'https://images.unsplash.com/photo-1519708227418-c8fd9a32b7a2?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Prawns', Decimal('400'), 'g'), ('Coconut Milk', Decimal('200'), 'ml'), ('Onion', Decimal('1'), 'pieces'), ('Green Chili', Decimal('2'), 'pieces'), ('Turmeric', Decimal('1'), 'tsp')],
                'instructions': 'Cook prawns in coconut milk with onion and mild spices until smooth and creamy.'
            },
            {
                'name': 'Mishti Doi', 'region': 'West Bengal', 'category': 'Desserts', 'is_vegetarian': True,
                'description': 'Sweet fermented yogurt, a classic Bengali dessert.',
                'preparation_time': 15, 'cooking_time': 0, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Yogurt', Decimal('500'), 'ml'), ('Sugar', Decimal('80'), 'g'), ('Cardamom', Decimal('1'), 'tsp')],
                'instructions': 'Set sweetened yogurt in earthen cups or bowls and chill until thick and creamy.'
            },
            {
                'name': 'Rasgulla', 'region': 'West Bengal', 'category': 'Desserts', 'is_vegetarian': True,
                'description': 'Soft cheese balls in sugar syrup.',
                'preparation_time': 30, 'cooking_time': 20, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Chenna', Decimal('300'), 'g'), ('Sugar', Decimal('200'), 'g'), ('Water', Decimal('500'), 'ml'), ('Cardamom', Decimal('1'), 'tsp')],
                'instructions': 'Shape chenna into balls, cook in sugar syrup, and chill before serving.'
            },
            {
                'name': 'Sandesh', 'region': 'West Bengal', 'category': 'Desserts', 'is_vegetarian': True,
                'description': 'Sweet milk-based Bengali confection.',
                'preparation_time': 20, 'cooking_time': 15, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Chenna', Decimal('250'), 'g'), ('Sugar', Decimal('120'), 'g'), ('Cardamom', Decimal('1'), 'tsp'), ('Pistachio', Decimal('20'), 'g')],
                'instructions': 'Cook chenna with sugar and cardamom, then shape into delicate sweets.'
            },
            {
                'name': 'Luchi', 'region': 'West Bengal', 'category': 'Breads', 'is_vegetarian': True,
                'description': 'Deep-fried bread served with aloo dum or curries.',
                'preparation_time': 20, 'cooking_time': 15, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1559847844-5315695dadae?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Maida', Decimal('250'), 'g'), ('Water', Decimal('120'), 'ml'), ('Oil', Decimal('200'), 'ml')],
                'instructions': 'Knead a smooth dough, roll into small discs, and deep fry puffed.'
            },
            {
                'name': 'Bengali Khichuri', 'region': 'West Bengal', 'category': 'Rice', 'is_vegetarian': True,
                'description': 'A comforting rice and lentil preparation flavored with spices.',
                'preparation_time': 20, 'cooking_time': 30, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1547592166-23ac45744acd?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Rice', Decimal('250'), 'g'), ('Moong Dal', Decimal('100'), 'g'), ('Vegetables', Decimal('200'), 'g'), ('Turmeric', Decimal('1'), 'tsp'), ('Ghee', Decimal('20'), 'g')],
                'instructions': 'Cook rice and lentils together with vegetables and fragrant spices until soft.'
            },
            {
                'name': 'Vada Pav', 'region': 'Maharashtra', 'category': 'Street Food', 'is_vegetarian': True,
                'description': 'Mumbai street sandwich with potato vada in a bun.',
                'preparation_time': 20, 'cooking_time': 25, 'default_servings': 3,
                'image': 'https://images.unsplash.com/photo-1534939561126-855b8675edd7?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Potato', Decimal('200'), 'g'), ('Bread Bun', Decimal('3'), 'pieces'), ('Chili Garlic Paste', Decimal('20'), 'g'), ('Oil', Decimal('200'), 'ml')],
                'instructions': 'Prepare and fry potato vada, then serve in buns with spicy chutney.'
            },
            {
                'name': 'Misal Pav', 'region': 'Maharashtra', 'category': 'Street Food', 'is_vegetarian': True,
                'description': 'A spicy curry of sprouts and onions served with buns.',
                'preparation_time': 20, 'cooking_time': 30, 'default_servings': 3,
                'image': 'https://images.unsplash.com/photo-1534939561126-855b8675edd7?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Sprouts', Decimal('250'), 'g'), ('Onion', Decimal('1'), 'pieces'), ('Pav', Decimal('3'), 'pieces'), ('Chili Powder', Decimal('2'), 'tsp')],
                'instructions': 'Cook the sprout curry, garnish with onions and farsan, and serve with pav.'
            },
            {
                'name': 'Pav Bhaji', 'region': 'Maharashtra', 'category': 'Street Food', 'is_vegetarian': True,
                'description': 'Mashed vegetable curry served with toasted buns.',
                'preparation_time': 20, 'cooking_time': 25, 'default_servings': 3,
                'image': 'https://images.unsplash.com/photo-1534939561126-855b8675edd7?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Potato', Decimal('200'), 'g'), ('Cauliflower', Decimal('200'), 'g'), ('Tomato', Decimal('2'), 'pieces'), ('Pav', Decimal('3'), 'pieces'), ('Bhaji Masala', Decimal('20'), 'g')],
                'instructions': 'Cook and mash the vegetables with spices, then serve with toasted buns.'
            },
            {
                'name': 'Poha', 'region': 'Maharashtra', 'category': 'Breakfast', 'is_vegetarian': True,
                'description': 'Flattened rice sautéed with onions, potatoes, and spices.',
                'preparation_time': 10, 'cooking_time': 15, 'default_servings': 2,
                'image': 'https://images.unsplash.com/photo-1534939561126-855b8675edd7?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Flattened Rice', Decimal('200'), 'g'), ('Potato', Decimal('100'), 'g'), ('Onion', Decimal('1'), 'pieces'), ('Peas', Decimal('50'), 'g'), ('Mustard Seeds', Decimal('1'), 'tsp')],
                'instructions': 'Sauté onions and potatoes, add poha and seasoning, and cook until soft.'
            },
            {
                'name': 'Sabudana Khichdi', 'region': 'Maharashtra', 'category': 'Breakfast', 'is_vegetarian': True,
                'description': 'Pearl tapioca stir-fry with peanuts and potatoes.',
                'preparation_time': 15, 'cooking_time': 15, 'default_servings': 2,
                'image': 'https://images.unsplash.com/photo-1534939561126-855b8675edd7?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Sabudana', Decimal('200'), 'g'), ('Potato', Decimal('100'), 'g'), ('Peanuts', Decimal('30'), 'g'), ('Cumin', Decimal('1'), 'tsp'), ('Green Chili', Decimal('1'), 'pieces')],
                'instructions': 'Soak sabudana, sauté potatoes, and combine with peanuts and spices.'
            },
            {
                'name': 'Puran Poli', 'region': 'Maharashtra', 'category': 'Desserts', 'is_vegetarian': True,
                'description': 'Sweet flatbread stuffed with jaggery and lentils.',
                'preparation_time': 20, 'cooking_time': 25, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Wheat Flour', Decimal('200'), 'g'), ('Chana Dal', Decimal('150'), 'g'), ('Jaggery', Decimal('150'), 'g'), ('Cardamom', Decimal('1'), 'tsp')],
                'instructions': 'Cook dal with jaggery, stuff into flatbread, and roast until golden.'
            },
            {
                'name': 'Thalipeeth', 'region': 'Maharashtra', 'category': 'Breakfast', 'is_vegetarian': True,
                'description': 'Protein-rich multi-grain flatbread with herbs and spices.',
                'preparation_time': 20, 'cooking_time': 15, 'default_servings': 3,
                'image': 'https://images.unsplash.com/photo-1559847844-5315695dadae?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Bajra Flour', Decimal('200'), 'g'), ('Jowar Flour', Decimal('100'), 'g'), ('Onion', Decimal('1'), 'pieces'), ('Coriander', Decimal('10'), 'g'), ('Ghee', Decimal('20'), 'g')],
                'instructions': 'Mix flours and herbs, roll into flatbreads, and cook on a skillet.'
            },
            {
                'name': 'Bharli Vangi', 'region': 'Maharashtra', 'category': 'Curries', 'is_vegetarian': True,
                'description': 'Stuffed brinjal cooked in a coconut-based masala.',
                'preparation_time': 20, 'cooking_time': 25, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Brinjal', Decimal('300'), 'g'), ('Coconut', Decimal('100'), 'g'), ('Onion', Decimal('1'), 'pieces'), ('Peanuts', Decimal('20'), 'g'), ('Chili Powder', Decimal('2'), 'tsp')],
                'instructions': 'Stuff eggplants with masala and cook until tender in the curry base.'
            },
            {
                'name': 'Kothimbir Vadi', 'region': 'Maharashtra', 'category': 'Snacks', 'is_vegetarian': True,
                'description': 'Coriander fritters with gram flour and chillies.',
                'preparation_time': 15, 'cooking_time': 20, 'default_servings': 3,
                'image': 'https://images.unsplash.com/photo-1534939561126-855b8675edd7?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Gram Flour', Decimal('200'), 'g'), ('Coriander', Decimal('100'), 'g'), ('Green Chili', Decimal('2'), 'pieces'), ('Cumin', Decimal('1'), 'tsp'), ('Oil', Decimal('200'), 'ml')],
                'instructions': 'Mix batter, steam or fry, and cut into squares.'
            },
            {
                'name': 'Modak', 'region': 'Maharashtra', 'category': 'Desserts', 'is_vegetarian': True,
                'description': 'Steamed sweet dumplings with coconut-jaggery filling.',
                'preparation_time': 20, 'cooking_time': 20, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Rice Flour', Decimal('200'), 'g'), ('Coconut', Decimal('100'), 'g'), ('Jaggery', Decimal('150'), 'g'), ('Cardamom', Decimal('1'), 'tsp')],
                'instructions': 'Make the coconut-jaggery filling and steam it in rice flour shells.'
            },
            {
                'name': 'Shrikhand', 'region': 'Maharashtra', 'category': 'Desserts', 'is_vegetarian': True,
                'description': 'Sweet strained yogurt flavored with saffron and cardamom.',
                'preparation_time': 15, 'cooking_time': 0, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Yogurt', Decimal('500'), 'ml'), ('Sugar', Decimal('100'), 'g'), ('Saffron', Decimal('1'), 'tsp'), ('Cardamom', Decimal('1'), 'tsp')],
                'instructions': 'Strain yogurt, sweeten it, and chill with saffron and cardamom.'
            },
            {
                'name': 'Dhokla', 'region': 'Gujarat', 'category': 'Gujarati', 'is_vegetarian': True,
                'description': 'Soft steamed savory snack made from besan.',
                'preparation_time': 20, 'cooking_time': 15, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1534939561126-855b8675edd7?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Gram Flour', Decimal('200'), 'g'), ('Yogurt', Decimal('150'), 'ml'), ('Green Chili', Decimal('2'), 'pieces'), ('Mustard Seeds', Decimal('1'), 'tsp')],
                'instructions': 'Mix and ferment batter, steam it, and garnish with tempering.'
            },
            {
                'name': 'Khandvi', 'region': 'Gujarat', 'category': 'Gujarati', 'is_vegetarian': True,
                'description': 'Rolled gram flour ribbons with a savory tempering.',
                'preparation_time': 20, 'cooking_time': 15, 'default_servings': 3,
                'image': 'https://images.unsplash.com/photo-1534939561126-855b8675edd7?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Gram Flour', Decimal('200'), 'g'), ('Yogurt', Decimal('150'), 'ml'), ('Coconut', Decimal('50'), 'g'), ('Mustard Seeds', Decimal('1'), 'tsp')],
                'instructions': 'Cook gram flour batter, spread thin, roll into strips, and garnish.'
            },
            {
                'name': 'Thepla', 'region': 'Gujarat', 'category': 'Gujarati', 'is_vegetarian': True,
                'description': 'Spiced flatbread flavored with methi and sesame.',
                'preparation_time': 20, 'cooking_time': 15, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1559847844-5315695dadae?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Whole Wheat Flour', Decimal('200'), 'g'), ('Fenugreek Leaves', Decimal('100'), 'g'), ('Sesame Seeds', Decimal('20'), 'g'), ('Yogurt', Decimal('50'), 'ml')],
                'instructions': 'Mix the dough, flatten, and cook on a tawa until done.'
            },
            {
                'name': 'Fafda', 'region': 'Gujarat', 'category': 'Gujarati', 'is_vegetarian': True,
                'description': 'Crunchy gram flour snack traditionally enjoyed with chutney.',
                'preparation_time': 20, 'cooking_time': 20, 'default_servings': 3,
                'image': 'https://images.unsplash.com/photo-1534939561126-855b8675edd7?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Gram Flour', Decimal('200'), 'g'), ('Baking Soda', Decimal('1'), 'tsp'), ('Ghee', Decimal('20'), 'g'), ('Oil', Decimal('200'), 'ml')],
                'instructions': 'Prepare a thick batter, pipe into fritters, and deep fry crisp.'
            },
            {
                'name': 'Jalebi', 'region': 'Gujarat', 'category': 'Desserts', 'is_vegetarian': True,
                'description': 'Crisp orange pretzel-like sweets soaked in sugar syrup.',
                'preparation_time': 20, 'cooking_time': 15, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Maida', Decimal('200'), 'g'), ('Yogurt', Decimal('60'), 'ml'), ('Sugar', Decimal('200'), 'g'), ('Water', Decimal('200'), 'ml')],
                'instructions': 'Make batter, pipe spirals into hot oil, and soak in sugar syrup.'
            },
            {
                'name': 'Undhiyu', 'region': 'Gujarat', 'category': 'Gujarati', 'is_vegetarian': True,
                'description': 'A mixed-vegetable curry with a rich, aromatic masala.',
                'preparation_time': 25, 'cooking_time': 35, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Potato', Decimal('200'), 'g'), ('Sweet Potato', Decimal('150'), 'g'), ('Beans', Decimal('100'), 'g'), ('Methi', Decimal('50'), 'g'), ('Coconut', Decimal('50'), 'g')],
                'instructions': 'Cook the mixed vegetables and masala together until rich and hearty.'
            },
            {
                'name': 'Gujarati Kadhi', 'region': 'Gujarat', 'category': 'Gujarati', 'is_vegetarian': True,
                'description': 'A tangy yogurt curry with gram flour and vegetables.',
                'preparation_time': 20, 'cooking_time': 25, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Yogurt', Decimal('250'), 'ml'), ('Gram Flour', Decimal('50'), 'g'), ('Fenugreek Seeds', Decimal('1'), 'tsp'), ('Curry Leaves', Decimal('10'), 'g')],
                'instructions': 'Whisk yogurt and gram flour, simmer with spices, and finish with a curry leaf tempering.'
            },
            {
                'name': 'Handvo', 'region': 'Gujarat', 'category': 'Gujarati', 'is_vegetarian': True,
                'description': 'A savory vegetable cake made with besan and rice.',
                'preparation_time': 20, 'cooking_time': 35, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1534939561126-855b8675edd7?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Gram Flour', Decimal('200'), 'g'), ('Rice Flour', Decimal('100'), 'g'), ('Bottle Gourd', Decimal('200'), 'g'), ('Yogurt', Decimal('100'), 'ml'), ('Cumin', Decimal('1'), 'tsp')],
                'instructions': 'Make the batter, pour into a pan, and bake or cook until firm and golden.'
            },
            {
                'name': 'Dal Dhokli', 'region': 'Gujarat', 'category': 'Gujarati', 'is_vegetarian': True,
                'description': 'A comforting wheat flour and lentil stew.',
                'preparation_time': 20, 'cooking_time': 30, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Toor Dal', Decimal('150'), 'g'), ('Wheat Flour', Decimal('200'), 'g'), ('Tamarind', Decimal('20'), 'g'), ('Turmeric', Decimal('1'), 'tsp')],
                'instructions': 'Cook lentils and make a wheat dough, then add shaped dough pieces to the stew.'
            },
            {
                'name': 'Sev Tameta', 'region': 'Gujarat', 'category': 'Gujarati', 'is_vegetarian': True,
                'description': 'Tomato curry finished with sev and a hint of sweetness.',
                'preparation_time': 15, 'cooking_time': 20, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Tomato', Decimal('3'), 'pieces'), ('Sev', Decimal('50'), 'g'), ('Cumin', Decimal('1'), 'tsp'), ('Sugar', Decimal('10'), 'g')],
                'instructions': 'Cook tomato curry, then top with sev and serve hot.'
            },
            {
                'name': 'Khakhra', 'region': 'Gujarat', 'category': 'Gujarati', 'is_vegetarian': True,
                'description': 'Thin, crispy roasted flatbread, perfect with tea.',
                'preparation_time': 20, 'cooking_time': 20, 'default_servings': 3,
                'image': 'https://images.unsplash.com/photo-1559847844-5315695dadae?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Whole Wheat Flour', Decimal('200'), 'g'), ('Oil', Decimal('30'), 'ml'), ('Salt', Decimal('1'), 'tsp')],
                'instructions': 'Roll thin dough discs, roast until crisp, and cool before storing.'
            },
            {
                'name': 'Dal Baati Churma', 'region': 'Rajasthan', 'category': 'Rajasthani', 'is_vegetarian': True,
                'description': 'A traditional Rajasthani meal of baked bati, dal, and sweet churma.',
                'preparation_time': 25, 'cooking_time': 40, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Wheat Flour', Decimal('300'), 'g'), ('Toor Dal', Decimal('200'), 'g'), ('Jaggery', Decimal('150'), 'g'), ('Ghee', Decimal('50'), 'g')],
                'instructions': 'Bake the bati, cook dal, and prepare churma with jaggery before serving together.'
            },
            {
                'name': 'Gatte Ki Sabzi', 'region': 'Rajasthan', 'category': 'Rajasthani', 'is_vegetarian': True,
                'description': 'Gram flour dumplings in a creamy yogurt curry.',
                'preparation_time': 20, 'cooking_time': 25, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Gram Flour', Decimal('200'), 'g'), ('Yogurt', Decimal('250'), 'ml'), ('Cumin', Decimal('1'), 'tsp'), ('Turmeric', Decimal('1'), 'tsp')],
                'instructions': 'Create gram flour dumplings, cook them in yogurt gravy, and finish with spices.'
            },
            {
                'name': 'Laal Maas', 'region': 'Rajasthan', 'category': 'Rajasthani', 'is_vegetarian': False,
                'description': 'Fiery Rajasthani mutton curry with red chili.',
                'preparation_time': 25, 'cooking_time': 45, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1547592166-23ac45744acd?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Mutton', Decimal('500'), 'g'), ('Red Chili Powder', Decimal('3'), 'tsp'), ('Yogurt', Decimal('100'), 'ml'), ('Onion', Decimal('2'), 'pieces')],
                'instructions': 'Cook mutton with a bold red chili masala until rich and fiery.'
            },
            {
                'name': 'Ker Sangri', 'region': 'Rajasthan', 'category': 'Rajasthani', 'is_vegetarian': True,
                'description': 'A dry beans and berry curry from the Thar desert.',
                'preparation_time': 20, 'cooking_time': 25, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Ker Pods', Decimal('200'), 'g'), ('Sangri', Decimal('200'), 'g'), ('Cumin', Decimal('1'), 'tsp'), ('Chili Powder', Decimal('2'), 'tsp')],
                'instructions': 'Cook the desert beans with spices until dry, aromatic, and flavorful.'
            },
            {
                'name': 'Bajre Ki Roti', 'region': 'Rajasthan', 'category': 'Rajasthani', 'is_vegetarian': True,
                'description': 'Pearl millet flatbread commonly served with ghee and curries.',
                'preparation_time': 15, 'cooking_time': 15, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1559847844-5315695dadae?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Pearl Millet Flour', Decimal('200'), 'g'), ('Water', Decimal('120'), 'ml'), ('Ghee', Decimal('20'), 'g')],
                'instructions': 'Knead millet flour, roll out, and cook dry on a flat pan.'
            },
            {
                'name': 'Pyaaz Ki Kachori', 'region': 'Rajasthan', 'category': 'Snacks', 'is_vegetarian': True,
                'description': 'Crispy onion-filled pastry from Rajasthan.',
                'preparation_time': 20, 'cooking_time': 20, 'default_servings': 3,
                'image': 'https://images.unsplash.com/photo-1534939561126-855b8675edd7?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Maida', Decimal('200'), 'g'), ('Onion', Decimal('2'), 'pieces'), ('Cumin', Decimal('1'), 'tsp'), ('Oil', Decimal('200'), 'ml')],
                'instructions': 'Fill pastry with onion filling and deep fry until crisp.'
            },
            {
                'name': 'Mirchi Vada', 'region': 'Rajasthan', 'category': 'Snacks', 'is_vegetarian': True,
                'description': 'Green chili fritters coated in gram flour batter.',
                'preparation_time': 15, 'cooking_time': 15, 'default_servings': 3,
                'image': 'https://images.unsplash.com/photo-1534939561126-855b8675edd7?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Green Chili', Decimal('6'), 'pieces'), ('Gram Flour', Decimal('200'), 'g'), ('Rice Flour', Decimal('50'), 'g'), ('Oil', Decimal('200'), 'ml')],
                'instructions': 'Coat chilies in batter and deep fry till crisp.'
            },
            {
                'name': 'Ghevar', 'region': 'Rajasthan', 'category': 'Desserts', 'is_vegetarian': True,
                'description': 'A traditional sweet disc with saffron, milk, and nuts.',
                'preparation_time': 30, 'cooking_time': 25, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Maida', Decimal('200'), 'g'), ('Milk', Decimal('200'), 'ml'), ('Sugar', Decimal('200'), 'g'), ('Saffron', Decimal('1'), 'tsp')],
                'instructions': 'Fry the batter into a honeycomb disc and soak it in sugar syrup.'
            },
            {
                'name': 'Mawa Kachori', 'region': 'Rajasthan', 'category': 'Desserts', 'is_vegetarian': True,
                'description': 'A rich sweet pastry filled with mawa and nuts.',
                'preparation_time': 25, 'cooking_time': 20, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Maida', Decimal('200'), 'g'), ('Mawa', Decimal('150'), 'g'), ('Sugar', Decimal('100'), 'g'), ('Cashew', Decimal('20'), 'g')],
                'instructions': 'Prepare the pastry, stuff with mawa filling, and fry until crisp.'
            },
            {
                'name': 'Sarson Ka Saag', 'region': 'Punjab', 'category': 'Punjabi', 'is_vegetarian': True,
                'description': 'Mustard greens cooked with spices and served with makki di roti.',
                'preparation_time': 20, 'cooking_time': 30, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Mustard Greens', Decimal('300'), 'g'), ('Spinach', Decimal('200'), 'g'), ('Makki Flour', Decimal('50'), 'g'), ('Ghee', Decimal('20'), 'g')],
                'instructions': 'Cook greens with spices until soft, then finish with ghee before serving.'
            },
            {
                'name': 'Makki Di Roti', 'region': 'Punjab', 'category': 'Punjabi', 'is_vegetarian': True,
                'description': 'Corn flatbread traditionally served with saag.',
                'preparation_time': 15, 'cooking_time': 15, 'default_servings': 3,
                'image': 'https://images.unsplash.com/photo-1559847844-5315695dadae?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Corn Flour', Decimal('200'), 'g'), ('Water', Decimal('120'), 'ml'), ('Ghee', Decimal('20'), 'g')],
                'instructions': 'Mix and knead the dough, then cook the rotis on a tawa.'
            },
            {
                'name': 'Chole Bhature', 'region': 'Punjab', 'category': 'Punjabi', 'is_vegetarian': True,
                'description': 'Spicy chickpea curry served with crispy fried breads.',
                'preparation_time': 25, 'cooking_time': 30, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Chickpeas', Decimal('250'), 'g'), ('Maida', Decimal('250'), 'g'), ('Tomato', Decimal('2'), 'pieces'), ('Onion', Decimal('1'), 'pieces')],
                'instructions': 'Cook the chole, fry bhatura, and serve together hot.'
            },
            {
                'name': 'Amritsari Fish', 'region': 'Punjab', 'category': 'Punjabi', 'is_vegetarian': False,
                'description': 'Crispy fried fish with a Punjabi spice coating.',
                'preparation_time': 20, 'cooking_time': 20, 'default_servings': 3,
                'image': 'https://images.unsplash.com/photo-1519708227418-c8fd9a32b7a2?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Fish', Decimal('400'), 'g'), ('Besan', Decimal('150'), 'g'), ('Turmeric', Decimal('1'), 'tsp'), ('Chili Powder', Decimal('2'), 'tsp'), ('Oil', Decimal('200'), 'ml')],
                'instructions': 'Coat fish with besan and spices, then deep fry until crisp.'
            },
            {
                'name': 'Rajma Chawal', 'region': 'Punjab', 'category': 'Punjabi', 'is_vegetarian': True,
                'description': 'A comforting combo of red kidney beans and rice.',
                'preparation_time': 20, 'cooking_time': 35, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1547592166-23ac45744acd?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Kidney Beans', Decimal('250'), 'g'), ('Rice', Decimal('300'), 'g'), ('Onion', Decimal('1'), 'pieces'), ('Tomato', Decimal('2'), 'pieces')],
                'instructions': 'Cook beans until soft, then serve with fluffy rice and a rich masala.'
            },
            {
                'name': 'Paneer Tikka', 'region': 'Punjab', 'category': 'Punjabi', 'is_vegetarian': True,
                'description': 'Char-grilled paneer cubes with yogurt and spices.',
                'preparation_time': 20, 'cooking_time': 20, 'default_servings': 3,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Paneer', Decimal('300'), 'g'), ('Yogurt', Decimal('100'), 'ml'), ('Capsicum', Decimal('1'), 'pieces'), ('Onion', Decimal('1'), 'pieces'), ('Ginger Garlic Paste', Decimal('20'), 'g')],
                'instructions': 'Marinate paneer and vegetables, then grill or roast until smoky.'
            },
            {
                'name': 'Lassi', 'region': 'Punjab', 'category': 'Punjabi', 'is_vegetarian': True,
                'description': 'Refreshing yogurt drink sweet or salty.',
                'preparation_time': 10, 'cooking_time': 0, 'default_servings': 2,
                'image': 'https://images.unsplash.com/photo-1547592166-23ac45744acd?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Yogurt', Decimal('300'), 'ml'), ('Water', Decimal('200'), 'ml'), ('Sugar', Decimal('20'), 'g'), ('Salt', Decimal('1'), 'tsp')],
                'instructions': 'Blend yogurt with water and sweet or salty seasoning until frothy.'
            },
            {
                'name': 'Yakhni', 'region': 'Kashmir', 'category': 'Kashmiri', 'is_vegetarian': False,
                'description': 'A light, aromatic mutton or chicken broth with yogurt.',
                'preparation_time': 20, 'cooking_time': 30, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1547592166-23ac45744acd?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Mutton', Decimal('500'), 'g'), ('Yogurt', Decimal('200'), 'ml'), ('Ginger', Decimal('1'), 'pieces'), ('Cumin', Decimal('1'), 'tsp')],
                'instructions': 'Simmer the meat gently with yogurt and spices until aromatic and tender.'
            },
            {
                'name': 'Gushtaba', 'region': 'Kashmir', 'category': 'Kashmiri', 'is_vegetarian': False,
                'description': 'Kashmiri meatballs in a velvety yogurt gravy.',
                'preparation_time': 25, 'cooking_time': 35, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Mutton Mince', Decimal('400'), 'g'), ('Yogurt', Decimal('200'), 'ml'), ('Ginger Garlic Paste', Decimal('20'), 'g'), ('Chili Powder', Decimal('2'), 'tsp')],
                'instructions': 'Make meatballs, cook them in yogurt gravy, and simmer gently until tender.'
            },
            {
                'name': 'Rista', 'region': 'Kashmir', 'category': 'Kashmiri', 'is_vegetarian': False,
                'description': 'Large mutton meatballs in a rich brown gravy.',
                'preparation_time': 25, 'cooking_time': 45, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Mutton', Decimal('500'), 'g'), ('Yogurt', Decimal('200'), 'ml'), ('Onion', Decimal('2'), 'pieces'), ('Ginger Garlic Paste', Decimal('20'), 'g')],
                'instructions': 'Cook mutton mince into balls and simmer with yogurt and spice gravy.'
            },
            {
                'name': 'Kashmiri Pulao', 'region': 'Kashmir', 'category': 'Kashmiri', 'is_vegetarian': True,
                'description': 'Aromatic rice with dried fruits and saffron.',
                'preparation_time': 20, 'cooking_time': 30, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1547592166-23ac45744acd?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Basmati Rice', Decimal('300'), 'g'), ('Saffron', Decimal('1'), 'tsp'), ('Cashew', Decimal('30'), 'g'), ('Raisins', Decimal('30'), 'g'), ('Ghee', Decimal('30'), 'g')],
                'instructions': 'Cook rice with saffron and dry fruits, then fluff and serve fragrant.'
            },
            {
                'name': 'Kahwa', 'region': 'Kashmir', 'category': 'Kashmiri', 'is_vegetarian': True,
                'description': 'Green tea brewed with saffron, almonds, and spices.',
                'preparation_time': 10, 'cooking_time': 10, 'default_servings': 2,
                'image': 'https://images.unsplash.com/photo-1495474472287-4d71bcdd2085?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Green Tea', Decimal('2'), 'tsp'), ('Saffron', Decimal('1'), 'tsp'), ('Almond', Decimal('10'), 'g'), ('Cardamom', Decimal('1'), 'tsp')],
                'instructions': 'Steep tea with saffron, almonds, and cardamom in hot water until fragrant.'
            },
            {
                'name': 'Awadhi Biryani', 'region': 'Uttar Pradesh', 'category': 'Biryani', 'is_vegetarian': False,
                'description': 'A subtle, fragrant biryani inspired by Lucknowi cuisine.',
                'preparation_time': 30, 'cooking_time': 45, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1547592166-23ac45744acd?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Basmati Rice', Decimal('300'), 'g'), ('Chicken', Decimal('500'), 'g'), ('Yogurt', Decimal('200'), 'ml'), ('Saffron', Decimal('1'), 'tsp'), ('Onion', Decimal('2'), 'pieces')],
                'instructions': 'Layer the marinated meat and cooked rice, then finish on dum heat.'
            },
            {
                'name': 'Galouti Kebab', 'region': 'Uttar Pradesh', 'category': 'Awadhi', 'is_vegetarian': False,
                'description': 'Soft, melt-in-the-mouth kebabs from Lucknow.',
                'preparation_time': 25, 'cooking_time': 20, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1547592166-23ac45744acd?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Mutton Mince', Decimal('400'), 'g'), ('Onion', Decimal('1'), 'pieces'), ('Ginger Garlic Paste', Decimal('20'), 'g'), ('Cardamom', Decimal('1'), 'tsp')],
                'instructions': 'Mix spices into the mince, shape into kebabs, and sear until soft and cooked.'
            },
            {
                'name': 'Shami Kebab', 'region': 'Uttar Pradesh', 'category': 'Awadhi', 'is_vegetarian': False,
                'description': 'Flattened kebabs made from lentils and minced meat.',
                'preparation_time': 25, 'cooking_time': 20, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1547592166-23ac45744acd?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Mutton Mince', Decimal('400'), 'g'), ('Chana Dal', Decimal('100'), 'g'), ('Onion', Decimal('1'), 'pieces'), ('Green Chili', Decimal('2'), 'pieces')],
                'instructions': 'Cook the dal and mince together, shape into kebabs, and pan-fry.'
            },
            {
                'name': 'Kakori Kebab', 'region': 'Uttar Pradesh', 'category': 'Awadhi', 'is_vegetarian': False,
                'description': 'Finely textured kebabs with delicate aromatic spices.',
                'preparation_time': 25, 'cooking_time': 20, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1547592166-23ac45744acd?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Mutton Mince', Decimal('400'), 'g'), ('Onion', Decimal('1'), 'pieces'), ('Cumin', Decimal('1'), 'tsp'), ('Cardamom', Decimal('1'), 'tsp')],
                'instructions': 'Blend the mince with spices, shape into kebabs, and grill until succulent.'
            },
            {
                'name': 'Lucknowi Nihari', 'region': 'Uttar Pradesh', 'category': 'Awadhi', 'is_vegetarian': False,
                'description': 'Slow-cooked beef or mutton stew with rich spices.',
                'preparation_time': 30, 'cooking_time': 60, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1547592166-23ac45744acd?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Mutton', Decimal('500'), 'g'), ('Onion', Decimal('2'), 'pieces'), ('Ginger Garlic Paste', Decimal('20'), 'g'), ('Whole Spices', Decimal('20'), 'g')],
                'instructions': 'Slow cook the meat with spices until rich, thick, and aromatic.'
            },
            {
                'name': 'Awadhi Korma', 'region': 'Uttar Pradesh', 'category': 'Awadhi', 'is_vegetarian': False,
                'description': 'A royal curry with yogurt, nuts, and aromatic spices.',
                'preparation_time': 25, 'cooking_time': 35, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1547592166-23ac45744acd?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Chicken', Decimal('500'), 'g'), ('Yogurt', Decimal('200'), 'ml'), ('Cashew', Decimal('30'), 'g'), ('Onion', Decimal('2'), 'pieces'), ('Garam Masala', Decimal('1'), 'tsp')],
                'instructions': 'Cook the chicken in a rich yogurt and nut gravy with aromatic whole spices.'
            },
            {
                'name': 'Bedmi Puri', 'region': 'Uttar Pradesh', 'category': 'Breads', 'is_vegetarian': True,
                'description': 'Spiced puri made with a lentil-enriched dough.',
                'preparation_time': 20, 'cooking_time': 15, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1559847844-5315695dadae?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Wheat Flour', Decimal('200'), 'g'), ('Urad Dal', Decimal('50'), 'g'), ('Oil', Decimal('200'), 'ml'), ('Salt', Decimal('1'), 'tsp')],
                'instructions': 'Blend the lentil flour into the dough and deep fry until puffed.'
            },
            {
                'name': 'Aloo Puri', 'region': 'Uttar Pradesh', 'category': 'Breads', 'is_vegetarian': True,
                'description': 'Deep-fried puri served with spicy potato curry.',
                'preparation_time': 20, 'cooking_time': 20, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1559847844-5315695dadae?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Wheat Flour', Decimal('200'), 'g'), ('Potato', Decimal('200'), 'g'), ('Oil', Decimal('200'), 'ml'), ('Turmeric', Decimal('1'), 'tsp')],
                'instructions': 'Fry the puris and serve them with a robust potato curry.'
            },
            {
                'name': 'Banarasi Kachori', 'region': 'Uttar Pradesh', 'category': 'Snacks', 'is_vegetarian': True,
                'description': 'Crispy stuffed kachori from Banaras.',
                'preparation_time': 20, 'cooking_time': 20, 'default_servings': 3,
                'image': 'https://images.unsplash.com/photo-1534939561126-855b8675edd7?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Maida', Decimal('200'), 'g'), ('Moong Dal', Decimal('100'), 'g'), ('Cumin', Decimal('1'), 'tsp'), ('Oil', Decimal('200'), 'ml')],
                'instructions': 'Fill the pastry with spiced lentils and deep fry until crisp.'
            },
            {
                'name': 'Banarasi Tamatar Chaat', 'region': 'Uttar Pradesh', 'category': 'Street Food', 'is_vegetarian': True,
                'description': 'Tangy tomato chaat with chutneys and crunchy toppings.',
                'preparation_time': 15, 'cooking_time': 0, 'default_servings': 2,
                'image': 'https://images.unsplash.com/photo-1534939561126-855b8675edd7?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Tomato', Decimal('2'), 'pieces'), ('Onion', Decimal('1'), 'pieces'), ('Chaat Masala', Decimal('1'), 'tsp'), ('Mint Chutney', Decimal('20'), 'g')],
                'instructions': 'Dice tomatoes and onions, toss with chutneys and chaat masala, and serve.'
            },
            {
                'name': 'Litti Chokha', 'region': 'Bihar', 'category': 'Bihar', 'is_vegetarian': True,
                'description': 'Baked wheat stuffing with a smoky brinjal and potato mash.',
                'preparation_time': 20, 'cooking_time': 30, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Wheat Flour', Decimal('200'), 'g'), ('Sattu', Decimal('150'), 'g'), ('Potato', Decimal('200'), 'g'), ('Brinjal', Decimal('200'), 'g')],
                'instructions': 'Bake the stuffed litti and prepare chokha using roasted eggplant and potato.'
            },
            {
                'name': 'Sattu Paratha', 'region': 'Bihar', 'category': 'Bihar', 'is_vegetarian': True,
                'description': 'Stuffed paratha with roasted gram flour.',
                'preparation_time': 20, 'cooking_time': 20, 'default_servings': 3,
                'image': 'https://images.unsplash.com/photo-1559847844-5315695dadae?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Wheat Flour', Decimal('200'), 'g'), ('Sattu', Decimal('150'), 'g'), ('Onion', Decimal('1'), 'pieces'), ('Cumin', Decimal('1'), 'tsp')],
                'instructions': 'Stuff the dough with sattu mix and cook until golden.'
            },
            {
                'name': 'Dal Pitha', 'region': 'Bihar', 'category': 'Bihar', 'is_vegetarian': True,
                'description': 'Steamed rice dumplings with lentil filling.',
                'preparation_time': 20, 'cooking_time': 20, 'default_servings': 3,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Rice Flour', Decimal('200'), 'g'), ('Toor Dal', Decimal('100'), 'g'), ('Onion', Decimal('1'), 'pieces'), ('Ginger', Decimal('1'), 'pieces')],
                'instructions': 'Shape rice flour dough into pithas and steam with seasoned dal filling.'
            },
            {
                'name': 'Thekua', 'region': 'Bihar', 'category': 'Desserts', 'is_vegetarian': True,
                'description': 'Crisp wheat flour cookies traditionally prepared during festivals.',
                'preparation_time': 20, 'cooking_time': 15, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Wheat Flour', Decimal('200'), 'g'), ('Jaggery', Decimal('100'), 'g'), ('Sesame Seeds', Decimal('20'), 'g'), ('Ghee', Decimal('30'), 'g')],
                'instructions': 'Prepare the dough, shape donuts, and deep fry until crisp.'
            },
            {
                'name': 'Khaja', 'region': 'Bihar', 'category': 'Desserts', 'is_vegetarian': True,
                'description': 'Layered flaky sweet made from maida and sugar.',
                'preparation_time': 25, 'cooking_time': 20, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Maida', Decimal('200'), 'g'), ('Sugar', Decimal('200'), 'g'), ('Ghee', Decimal('50'), 'g'), ('Cardamom', Decimal('1'), 'tsp')],
                'instructions': 'Layer and fry the pastry, then dip in sugar syrup.'
            },
            {
                'name': 'Champaran Chicken', 'region': 'Bihar', 'category': 'Bihar', 'is_vegetarian': False,
                'description': 'A famous chicken preparation from Bihar with bold flavors.',
                'preparation_time': 20, 'cooking_time': 30, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1547592166-23ac45744acd?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Chicken', Decimal('500'), 'g'), ('Onion', Decimal('1'), 'pieces'), ('Yogurt', Decimal('100'), 'ml'), ('Ginger Garlic Paste', Decimal('20'), 'g'), ('Red Chili', Decimal('2'), 'tsp')],
                'instructions': 'Marinate chicken and cook with yogurt and aromatic spices until tender.'
            },
            {
                'name': 'Dalma', 'region': 'Odisha', 'category': 'Odisha', 'is_vegetarian': True,
                'description': 'A wholesome lentil and vegetable curry with a mild tempering.',
                'preparation_time': 20, 'cooking_time': 30, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Toor Dal', Decimal('200'), 'g'), ('Pumpkin', Decimal('200'), 'g'), ('Beans', Decimal('100'), 'g'), ('Cumin', Decimal('1'), 'tsp'), ('Mustard Seeds', Decimal('1'), 'tsp')],
                'instructions': 'Cook lentils and vegetables together with mild spices and a mustard tempering.'
            },
            {
                'name': 'Pakhala Bhata', 'region': 'Odisha', 'category': 'Odisha', 'is_vegetarian': True,
                'description': 'Traditional fermented rice served with curry and vegetables.',
                'preparation_time': 10, 'cooking_time': 0, 'default_servings': 2,
                'image': 'https://images.unsplash.com/photo-1547592166-23ac45744acd?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Rice', Decimal('200'), 'g'), ('Water', Decimal('200'), 'ml'), ('Cucumber', Decimal('100'), 'g'), ('Lemon', Decimal('1'), 'pieces')],
                'instructions': 'Soak cooked rice in water overnight and serve chilled with side dishes.'
            },
            {
                'name': 'Chhena Poda', 'region': 'Odisha', 'category': 'Desserts', 'is_vegetarian': True,
                'description': 'Baked sweet cheese dessert with a caramel edge.',
                'preparation_time': 20, 'cooking_time': 30, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Chenna', Decimal('300'), 'g'), ('Sugar', Decimal('150'), 'g'), ('Cardamom', Decimal('1'), 'tsp'), ('Ghee', Decimal('30'), 'g')],
                'instructions': 'Mix chenna and sugar, bake until golden, and serve warm or chilled.'
            },
            {
                'name': 'Macha Ghanta', 'region': 'Odisha', 'category': 'Odisha', 'is_vegetarian': False,
                'description': 'A rich fish curry of Odisha made with a hearty gravy.',
                'preparation_time': 20, 'cooking_time': 25, 'default_servings': 3,
                'image': 'https://images.unsplash.com/photo-1519708227418-c8fd9a32b7a2?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Fish', Decimal('400'), 'g'), ('Tomato', Decimal('2'), 'pieces'), ('Onion', Decimal('1'), 'pieces'), ('Turmeric', Decimal('1'), 'tsp'), ('Mustard Paste', Decimal('20'), 'g')],
                'instructions': 'Cook the fish in a flavorful spice and tomato gravy until tender.'
            },
            {
                'name': 'Dahi Baingan', 'region': 'Odisha', 'category': 'Odisha', 'is_vegetarian': True,
                'description': 'Eggplant curry finished with yogurt and a simple tempering.',
                'preparation_time': 20, 'cooking_time': 25, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Eggplant', Decimal('300'), 'g'), ('Yogurt', Decimal('200'), 'ml'), ('Cumin', Decimal('1'), 'tsp'), ('Mustard Seeds', Decimal('1'), 'tsp')],
                'instructions': 'Cook the eggplant, then add yogurt and tempering for a mild finish.'
            },
            {
                'name': 'Goan Fish Curry', 'region': 'Goa', 'category': 'Goan', 'is_vegetarian': False,
                'description': 'A tropical fish curry with coconut and a tangy broth.',
                'preparation_time': 20, 'cooking_time': 25, 'default_servings': 3,
                'image': 'https://images.unsplash.com/photo-1519708227418-c8fd9a32b7a2?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Fish', Decimal('400'), 'g'), ('Coconut Milk', Decimal('200'), 'ml'), ('Tomato', Decimal('2'), 'pieces'), ('Onion', Decimal('1'), 'pieces'), ('Ginger Garlic Paste', Decimal('20'), 'g')],
                'instructions': 'Prepare the coconut-tomato base and simmer the fish until cooked through.'
            },
            {
                'name': 'Chicken Xacuti', 'region': 'Goa', 'category': 'Goan', 'is_vegetarian': False,
                'description': 'A complex Goan chicken curry with coconut and spices.',
                'preparation_time': 25, 'cooking_time': 35, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1547592166-23ac45744acd?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Chicken', Decimal('500'), 'g'), ('Coconut', Decimal('100'), 'g'), ('Onion', Decimal('2'), 'pieces'), ('Ginger Garlic Paste', Decimal('20'), 'g'), ('Cloves', Decimal('2'), 'pieces')],
                'instructions': 'Blend the masala, simmer with chicken and coconut, and cook until richly coated.'
            },
            {
                'name': 'Pork Vindaloo', 'region': 'Goa', 'category': 'Goan', 'is_vegetarian': False,
                'description': 'A fiery pork curry marinated with vinegar and spices.',
                'preparation_time': 25, 'cooking_time': 45, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1547592166-23ac45744acd?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Pork', Decimal('500'), 'g'), ('Vinegar', Decimal('50'), 'ml'), ('Onion', Decimal('2'), 'pieces'), ('Chili Powder', Decimal('2'), 'tsp'), ('Ginger Garlic Paste', Decimal('20'), 'g')],
                'instructions': 'Marinate pork with vinegar and spices, then simmer until tender and fiery.'
            },
            {
                'name': 'Goan Prawn Curry', 'region': 'Goa', 'category': 'Goan', 'is_vegetarian': False,
                'description': 'Sweet, spicy prawn curry with coconut and tamarind.',
                'preparation_time': 20, 'cooking_time': 25, 'default_servings': 3,
                'image': 'https://images.unsplash.com/photo-1519708227418-c8fd9a32b7a2?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Prawns', Decimal('400'), 'g'), ('Coconut Milk', Decimal('200'), 'ml'), ('Tamarind', Decimal('20'), 'g'), ('Onion', Decimal('1'), 'pieces'), ('Chili Powder', Decimal('2'), 'tsp')],
                'instructions': 'Cook the prawns in a coconut-tamarind gravy until glossy and fragrant.'
            },
            {
                'name': 'Sorpotel', 'region': 'Goa', 'category': 'Goan', 'is_vegetarian': False,
                'description': 'A rich Goan meat stew flavored with vinegar, chilies, and spices.',
                'preparation_time': 30, 'cooking_time': 60, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1547592166-23ac45744acd?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Pork', Decimal('500'), 'g'), ('Vinegar', Decimal('50'), 'ml'), ('Onion', Decimal('2'), 'pieces'), ('Chili Powder', Decimal('2'), 'tsp'), ('Ginger Garlic Paste', Decimal('20'), 'g')],
                'instructions': 'Slow-cook the meat with spices and vinegar until rich and glossy.'
            },
            {
                'name': 'Bebinca', 'region': 'Goa', 'category': 'Desserts', 'is_vegetarian': True,
                'description': 'Layered Goan dessert made with coconut milk, eggs, and flour.',
                'preparation_time': 30, 'cooking_time': 40, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Coconut Milk', Decimal('300'), 'ml'), ('Egg', Decimal('4'), 'pieces'), ('Flour', Decimal('150'), 'g'), ('Sugar', Decimal('200'), 'g')],
                'instructions': 'Layer the batter into a dish and bake slowly until each layer settles.'
            },
            {
                'name': 'Kerala Sadya', 'region': 'Kerala', 'category': 'Kerala', 'is_vegetarian': True,
                'description': 'A festive vegetarian feast with an array of dishes and rice.',
                'preparation_time': 45, 'cooking_time': 60, 'default_servings': 6,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Rice', Decimal('500'), 'g'), ('Coconut', Decimal('200'), 'g'), ('Vegetables', Decimal('300'), 'g'), ('Yogurt', Decimal('200'), 'ml'), ('Sambar', Decimal('200'), 'ml')],
                'instructions': 'Prepare a spread of rice, curries, and side dishes and serve as a complete feast.'
            },
            {
                'name': 'Kadala Curry', 'region': 'Kerala', 'category': 'Kerala', 'is_vegetarian': True,
                'description': 'Black chickpea curry with coconut and spice.',
                'preparation_time': 20, 'cooking_time': 30, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Black Chickpeas', Decimal('250'), 'g'), ('Coconut', Decimal('100'), 'g'), ('Onion', Decimal('1'), 'pieces'), ('Tomato', Decimal('1'), 'pieces')],
                'instructions': 'Cook chickpeas with a coconut masala until thick and aromatic.'
            },
            {
                'name': 'Beef Fry', 'region': 'Kerala', 'category': 'Kerala', 'is_vegetarian': False,
                'description': 'Spicy, dry Kerala-style beef fry.',
                'preparation_time': 20, 'cooking_time': 30, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1547592166-23ac45744acd?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Beef', Decimal('500'), 'g'), ('Onion', Decimal('2'), 'pieces'), ('Ginger Garlic Paste', Decimal('20'), 'g'), ('Curry Leaves', Decimal('10'), 'g')],
                'instructions': 'Sauté beef with spices and curry leaves until browned and dry.'
            },
            {
                'name': 'Fish Molee', 'region': 'Kerala', 'category': 'Kerala', 'is_vegetarian': False,
                'description': 'A mellow coconut fish curry with mild spices.',
                'preparation_time': 20, 'cooking_time': 25, 'default_servings': 3,
                'image': 'https://images.unsplash.com/photo-1519708227418-c8fd9a32b7a2?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Fish', Decimal('400'), 'g'), ('Coconut Milk', Decimal('200'), 'ml'), ('Onion', Decimal('1'), 'pieces'), ('Turmeric', Decimal('1'), 'tsp')],
                'instructions': 'Cook fish in a light coconut sauce with delicate spices until tender.'
            },
            {
                'name': 'Thoran', 'region': 'Kerala', 'category': 'Kerala', 'is_vegetarian': True,
                'description': 'A dry stir-fry of vegetables with coconut and mustard.',
                'preparation_time': 15, 'cooking_time': 15, 'default_servings': 3,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Cabbage', Decimal('200'), 'g'), ('Coconut', Decimal('50'), 'g'), ('Mustard Seeds', Decimal('1'), 'tsp'), ('Onion', Decimal('1'), 'pieces')],
                'instructions': 'Sauté vegetables with mustard and coconut until dry and fragrant.'
            },
            {
                'name': 'Malabar Chicken Curry', 'region': 'Kerala', 'category': 'Kerala', 'is_vegetarian': False,
                'description': 'A rich, coconut-laced chicken curry from Kerala.',
                'preparation_time': 20, 'cooking_time': 30, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1547592166-23ac45744acd?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Chicken', Decimal('500'), 'g'), ('Coconut Milk', Decimal('200'), 'ml'), ('Onion', Decimal('2'), 'pieces'), ('Ginger Garlic Paste', Decimal('20'), 'g')],
                'instructions': 'Cook the chicken in coconut milk with spices until tender and aromatic.'
            },
            {
                'name': 'Kerala Fish Curry', 'region': 'Kerala', 'category': 'Kerala', 'is_vegetarian': False,
                'description': 'A spicy tamarind and coconut fish curry from the coast.',
                'preparation_time': 20, 'cooking_time': 25, 'default_servings': 3,
                'image': 'https://images.unsplash.com/photo-1519708227418-c8fd9a32b7a2?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Fish', Decimal('400'), 'g'), ('Coconut Milk', Decimal('200'), 'ml'), ('Tamarind', Decimal('20'), 'g'), ('Onion', Decimal('1'), 'pieces'), ('Chili Powder', Decimal('2'), 'tsp')],
                'instructions': 'Prepare the curry base with coconut and tamarind, then simmer with fish.'
            },
            {
                'name': 'Payasam', 'region': 'Kerala', 'category': 'Desserts', 'is_vegetarian': True,
                'description': 'A sweet milk pudding with rice or semiya and nuts.',
                'preparation_time': 15, 'cooking_time': 20, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Rice', Decimal('100'), 'g'), ('Milk', Decimal('500'), 'ml'), ('Sugar', Decimal('150'), 'g'), ('Cashew', Decimal('20'), 'g')],
                'instructions': 'Cook the rice in milk with sugar and nuts until creamy and sweet.'
            },
            {
                'name': 'Samosa', 'region': 'India', 'category': 'Street Food', 'is_vegetarian': True,
                'description': 'Crispy pastry filled with spiced potatoes and peas.',
                'preparation_time': 20, 'cooking_time': 20, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1534939561126-855b8675edd7?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Maida', Decimal('200'), 'g'), ('Potato', Decimal('200'), 'g'), ('Peas', Decimal('100'), 'g'), ('Cumin', Decimal('1'), 'tsp'), ('Oil', Decimal('200'), 'ml')],
                'instructions': 'Prepare the filling, shape the triangles, and deep fry until crisp.'
            },
            {
                'name': 'Kachori', 'region': 'India', 'category': 'Street Food', 'is_vegetarian': True,
                'description': 'Stuffed pastry snack often served with chutney.',
                'preparation_time': 20, 'cooking_time': 20, 'default_servings': 3,
                'image': 'https://images.unsplash.com/photo-1534939561126-855b8675edd7?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Maida', Decimal('200'), 'g'), ('Moong Dal', Decimal('150'), 'g'), ('Cumin', Decimal('1'), 'tsp'), ('Oil', Decimal('200'), 'ml')],
                'instructions': 'Fill pastry with spiced lentils and deep fry until golden.'
            },
            {
                'name': 'Pani Puri', 'region': 'India', 'category': 'Street Food', 'is_vegetarian': True,
                'description': 'Crisp hollow puris filled with spicy tamarind water and chaat mix.',
                'preparation_time': 20, 'cooking_time': 15, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1534939561126-855b8675edd7?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Puri', Decimal('20'), 'pieces'), ('Tamarind Water', Decimal('200'), 'ml'), ('Potato', Decimal('100'), 'g'), ('Chickpeas', Decimal('100'), 'g')],
                'instructions': 'Fill puris with potato and chickpea mix, then add tamarind water just before serving.'
            },
            {
                'name': 'Golgappa', 'region': 'India', 'category': 'Street Food', 'is_vegetarian': True,
                'description': 'Crispy hollow puris that are filled with spiced water and chaat mix.',
                'preparation_time': 20, 'cooking_time': 15, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1534939561126-855b8675edd7?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Puri', Decimal('20'), 'pieces'), ('Tamarind Water', Decimal('200'), 'ml'), ('Potato', Decimal('100'), 'g'), ('Chickpeas', Decimal('100'), 'g')],
                'instructions': 'Prepare puris and fill with spicy tangy water and stuffing right before serving.'
            },
            {
                'name': 'Bhel Puri', 'region': 'India', 'category': 'Street Food', 'is_vegetarian': True,
                'description': 'Crisp puffed rice tossed with chutneys, onions, and sev.',
                'preparation_time': 15, 'cooking_time': 0, 'default_servings': 2,
                'image': 'https://images.unsplash.com/photo-1534939561126-855b8675edd7?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Puffed Rice', Decimal('100'), 'g'), ('Onion', Decimal('1'), 'pieces'), ('Sev', Decimal('50'), 'g'), ('Tamarind Chutney', Decimal('20'), 'g')],
                'instructions': 'Toss puffed rice with chutneys and toppings just before serving.'
            },
            {
                'name': 'Sev Puri', 'region': 'India', 'category': 'Street Food', 'is_vegetarian': True,
                'description': 'Crisp puris topped with potatoes, tamarind, and sev.',
                'preparation_time': 15, 'cooking_time': 0, 'default_servings': 2,
                'image': 'https://images.unsplash.com/photo-1534939561126-855b8675edd7?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Puri', Decimal('12'), 'pieces'), ('Potato', Decimal('100'), 'g'), ('Sev', Decimal('50'), 'g'), ('Tamarind Chutney', Decimal('20'), 'g')],
                'instructions': 'Top each puri with mashed potato, tamarind chutney, and sev.'
            },
            {
                'name': 'Dahi Puri', 'region': 'India', 'category': 'Street Food', 'is_vegetarian': True,
                'description': 'Puris topped with yogurt, potatoes, and a spicy chutney.',
                'preparation_time': 15, 'cooking_time': 0, 'default_servings': 2,
                'image': 'https://images.unsplash.com/photo-1534939561126-855b8675edd7?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Puri', Decimal('12'), 'pieces'), ('Yogurt', Decimal('200'), 'ml'), ('Potato', Decimal('100'), 'g'), ('Chaat Masala', Decimal('1'), 'tsp')],
                'instructions': 'Top each puri with potatoes, yogurt, and chutneys before serving.'
            },
            {
                'name': 'Aloo Tikki', 'region': 'India', 'category': 'Street Food', 'is_vegetarian': True,
                'description': 'Crisp potato patties served with chutney.',
                'preparation_time': 20, 'cooking_time': 20, 'default_servings': 3,
                'image': 'https://images.unsplash.com/photo-1534939561126-855b8675edd7?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Potato', Decimal('300'), 'g'), ('Cornflour', Decimal('30'), 'g'), ('Green Chili', Decimal('2'), 'pieces'), ('Oil', Decimal('200'), 'ml')],
                'instructions': 'Shape potato mixture into patties and shallow-fry until crisp.'
            },
            {
                'name': 'Kathi Roll', 'region': 'India', 'category': 'Street Food', 'is_vegetarian': False,
                'description': 'Rolled flatbread filled with kebabs or vegetables and sauces.',
                'preparation_time': 20, 'cooking_time': 20, 'default_servings': 2,
                'image': 'https://images.unsplash.com/photo-1534939561126-855b8675edd7?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Paratha', Decimal('2'), 'pieces'), ('Chicken', Decimal('200'), 'g'), ('Onion', Decimal('1'), 'pieces'), ('Mint Chutney', Decimal('20'), 'g')],
                'instructions': 'Fill the flatbread with cooked protein and vegetables, then fold and serve.'
            },
            {
                'name': 'Frankie', 'region': 'India', 'category': 'Street Food', 'is_vegetarian': True,
                'description': 'A popular wrap stuffed with vegetables and sauces.',
                'preparation_time': 20, 'cooking_time': 15, 'default_servings': 2,
                'image': 'https://images.unsplash.com/photo-1534939561126-855b8675edd7?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Flatbread', Decimal('2'), 'pieces'), ('Onion', Decimal('1'), 'pieces'), ('Capsicum', Decimal('1'), 'pieces'), ('Mayonnaise', Decimal('20'), 'ml')],
                'instructions': 'Fill a soft flatbread with vegetables and sauce, then roll and serve.'
            },
            {
                'name': 'Gulab Jamun', 'region': 'India', 'category': 'Desserts', 'is_vegetarian': True,
                'description': 'Soft khoya dumplings soaked in aromatic sugar syrup.',
                'preparation_time': 20, 'cooking_time': 25, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Khoya', Decimal('250'), 'g'), ('Maida', Decimal('50'), 'g'), ('Sugar', Decimal('200'), 'g'), ('Cardamom', Decimal('1'), 'tsp')],
                'instructions': 'Shape khoya mixture into dumplings, fry, and soak in sugar syrup.'
            },
            {
                'name': 'Rasmalai', 'region': 'India', 'category': 'Desserts', 'is_vegetarian': True,
                'description': 'Soft chenna discs soaked in chilled saffron milk.',
                'preparation_time': 25, 'cooking_time': 15, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Chenna', Decimal('250'), 'g'), ('Milk', Decimal('500'), 'ml'), ('Sugar', Decimal('100'), 'g'), ('Saffron', Decimal('1'), 'tsp')],
                'instructions': 'Prepare the chenna discs and soak them in sweet saffron milk.'
            },
            {
                'name': 'Imarti', 'region': 'India', 'category': 'Desserts', 'is_vegetarian': True,
                'description': 'A deep-fried sweet made from urad dal batter.',
                'preparation_time': 20, 'cooking_time': 20, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Urad Dal', Decimal('200'), 'g'), ('Sugar', Decimal('200'), 'g'), ('Cardamom', Decimal('1'), 'tsp'), ('Oil', Decimal('200'), 'ml')],
                'instructions': 'Prepare batter, fry in circular shapes, and soak in sugar syrup.'
            },
            {
                'name': 'Kaju Katli', 'region': 'India', 'category': 'Desserts', 'is_vegetarian': True,
                'description': 'Cashew fudge diamonds with a silky finish.',
                'preparation_time': 20, 'cooking_time': 15, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Cashew', Decimal('250'), 'g'), ('Sugar', Decimal('200'), 'g'), ('Milk', Decimal('100'), 'ml'), ('Cardamom', Decimal('1'), 'tsp')],
                'instructions': 'Blend cashews to a paste, cook with sugar, and shape into diamond cuts.'
            },
            {
                'name': 'Motichoor Laddu', 'region': 'India', 'category': 'Desserts', 'is_vegetarian': True,
                'description': 'Tiny gram flour pearls bound with sugar syrup.',
                'preparation_time': 25, 'cooking_time': 25, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Gram Flour', Decimal('200'), 'g'), ('Sugar', Decimal('200'), 'g'), ('Ghee', Decimal('50'), 'g'), ('Cardamom', Decimal('1'), 'tsp')],
                'instructions': 'Fry gram flour pearls, coat in syrup, and shape into laddus.'
            },
            {
                'name': 'Besan Laddu', 'region': 'India', 'category': 'Desserts', 'is_vegetarian': True,
                'description': 'Roasted gram flour laddus packed with ghee and nuts.',
                'preparation_time': 20, 'cooking_time': 20, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Gram Flour', Decimal('200'), 'g'), ('Sugar', Decimal('150'), 'g'), ('Ghee', Decimal('80'), 'g'), ('Cashew', Decimal('20'), 'g')],
                'instructions': 'Roast gram flour in ghee, mix with sugar, and shape into laddus.'
            },
            {
                'name': 'Boondi Laddu', 'region': 'India', 'category': 'Desserts', 'is_vegetarian': True,
                'description': 'Sweet boondi pearls shaped into soft laddus.',
                'preparation_time': 20, 'cooking_time': 20, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Gram Flour', Decimal('200'), 'g'), ('Sugar', Decimal('200'), 'g'), ('Ghee', Decimal('50'), 'g'), ('Cardamom', Decimal('1'), 'tsp')],
                'instructions': 'Fry boondi, bind with syrup, and shape into laddus.'
            },
            {
                'name': 'Gajar Halwa', 'region': 'North India', 'category': 'Desserts', 'is_vegetarian': True,
                'description': 'Slow-cooked carrot pudding with milk, sugar, and nuts.',
                'preparation_time': 20, 'cooking_time': 35, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Carrot', Decimal('300'), 'g'), ('Milk', Decimal('500'), 'ml'), ('Sugar', Decimal('150'), 'g'), ('Cashew', Decimal('20'), 'g')],
                'instructions': 'Cook grated carrots in milk until thick, then add sugar and nuts.'
            },
            {
                'name': 'Moong Dal Halwa', 'region': 'North India', 'category': 'Desserts', 'is_vegetarian': True,
                'description': 'Rich split moong dal pudding cooked in ghee and milk.',
                'preparation_time': 20, 'cooking_time': 30, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Moong Dal', Decimal('200'), 'g'), ('Ghee', Decimal('100'), 'g'), ('Sugar', Decimal('200'), 'g'), ('Milk', Decimal('200'), 'ml')],
                'instructions': 'Roast the dal in ghee, cook with milk and sugar until glossy and thick.'
            },
            {
                'name': 'Suji Halwa', 'region': 'India', 'category': 'Desserts', 'is_vegetarian': True,
                'description': 'Semolina dessert cooked with ghee, sugar, and nuts.',
                'preparation_time': 15, 'cooking_time': 20, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Semolina', Decimal('200'), 'g'), ('Ghee', Decimal('80'), 'g'), ('Sugar', Decimal('180'), 'g'), ('Cashew', Decimal('20'), 'g')],
                'instructions': 'Roast semolina in ghee, add sugar syrup, and finish with nuts.'
            },
            {
                'name': 'Kheer', 'region': 'India', 'category': 'Desserts', 'is_vegetarian': True,
                'description': 'Traditional rice pudding simmered with milk and cardamom.',
                'preparation_time': 15, 'cooking_time': 30, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Rice', Decimal('100'), 'g'), ('Milk', Decimal('500'), 'ml'), ('Sugar', Decimal('150'), 'g'), ('Cardamom', Decimal('1'), 'tsp')],
                'instructions': 'Cook rice in milk until soft, then sweeten and finish with cardamom.'
            },
            {
                'name': 'Rice Kheer', 'region': 'India', 'category': 'Desserts', 'is_vegetarian': True,
                'description': 'Classic rice pudding, often served at festivals.',
                'preparation_time': 15, 'cooking_time': 30, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Rice', Decimal('100'), 'g'), ('Milk', Decimal('500'), 'ml'), ('Sugar', Decimal('150'), 'g'), ('Cashew', Decimal('20'), 'g')],
                'instructions': 'Cook rice in milk until creamy, add sugar and nuts, and serve warm.'
            },
            {
                'name': 'Semiya Payasam', 'region': 'South India', 'category': 'Desserts', 'is_vegetarian': True,
                'description': 'Vermicelli pudding with milk, sugar, and nuts.',
                'preparation_time': 15, 'cooking_time': 20, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Vermicelli', Decimal('100'), 'g'), ('Milk', Decimal('500'), 'ml'), ('Sugar', Decimal('150'), 'g'), ('Cashew', Decimal('20'), 'g')],
                'instructions': 'Roast vermicelli, cook it in milk with sugar, and garnish with nuts.'
            },
            {
                'name': 'Basundi', 'region': 'Gujarat', 'category': 'Desserts', 'is_vegetarian': True,
                'description': 'A thick sweetened milk dish with saffron and cardamom.',
                'preparation_time': 15, 'cooking_time': 30, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Milk', Decimal('500'), 'ml'), ('Sugar', Decimal('150'), 'g'), ('Saffron', Decimal('1'), 'tsp'), ('Cardamom', Decimal('1'), 'tsp')],
                'instructions': 'Reduce milk slowly until thick, sweeten, and flavor with saffron.'
            },
            {
                'name': 'Kulfi', 'region': 'India', 'category': 'Desserts', 'is_vegetarian': True,
                'description': 'Dense frozen milk dessert with nuts and cardamom.',
                'preparation_time': 20, 'cooking_time': 30, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Milk', Decimal('500'), 'ml'), ('Sugar', Decimal('150'), 'g'), ('Cardamom', Decimal('1'), 'tsp'), ('Cashew', Decimal('20'), 'g')],
                'instructions': 'Reduce milk, sweeten, and freeze in molds with cardamom and nuts.'
            },
            {
                'name': 'Falooda', 'region': 'India', 'category': 'Desserts', 'is_vegetarian': True,
                'description': 'A chilled dessert drink with basil seeds, milk, and noodles.',
                'preparation_time': 15, 'cooking_time': 0, 'default_servings': 2,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Falooda Sev', Decimal('50'), 'g'), ('Milk', Decimal('300'), 'ml'), ('Syrup', Decimal('20'), 'ml'), ('Basil Seeds', Decimal('10'), 'g')],
                'instructions': 'Layer falooda sev, basil seeds, and milk, then serve chilled with syrup.'
            },
            {
                'name': 'Malpua', 'region': 'India', 'category': 'Desserts', 'is_vegetarian': True,
                'description': 'Sweet pancakes soaked in sugar syrup.',
                'preparation_time': 20, 'cooking_time': 20, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Flour', Decimal('200'), 'g'), ('Milk', Decimal('200'), 'ml'), ('Sugar', Decimal('200'), 'g'), ('Cardamom', Decimal('1'), 'tsp')],
                'instructions': 'Mix batter, fry pancakes, and soak them in sugar syrup.'
            },
            {
                'name': 'Peda', 'region': 'India', 'category': 'Desserts', 'is_vegetarian': True,
                'description': 'Milk fudge balls flavored with cardamom.',
                'preparation_time': 20, 'cooking_time': 20, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Milk', Decimal('500'), 'ml'), ('Sugar', Decimal('150'), 'g'), ('Cardamom', Decimal('1'), 'tsp'), ('Cashew', Decimal('20'), 'g')],
                'instructions': 'Reduce milk to a thick mass, add sugar, and shape into small peda.'
            },
            {
                'name': 'Barfi', 'region': 'India', 'category': 'Desserts', 'is_vegetarian': True,
                'description': 'Milk-based sweet bar often made with nuts or coconut.',
                'preparation_time': 20, 'cooking_time': 20, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Milk', Decimal('500'), 'ml'), ('Sugar', Decimal('150'), 'g'), ('Coconut', Decimal('100'), 'g'), ('Cashew', Decimal('20'), 'g')],
                'instructions': 'Cook the milk base until thick, pour into a tray, and set before slicing.'
            },
            {
                'name': 'Coconut Laddu', 'region': 'South India', 'category': 'Desserts', 'is_vegetarian': True,
                'description': 'Sweet coconut laddus with jaggery and nuts.',
                'preparation_time': 15, 'cooking_time': 15, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Coconut', Decimal('200'), 'g'), ('Jaggery', Decimal('150'), 'g'), ('Cashew', Decimal('20'), 'g'), ('Cardamom', Decimal('1'), 'tsp')],
                'instructions': 'Mix coconut with jaggery, shape into balls, and cool.'
            },
            {
                'name': 'Khichdi', 'region': 'India', 'category': 'Quick Meals', 'is_vegetarian': True,
                'description': 'Comforting rice and lentil dish with mild spices.',
                'preparation_time': 15, 'cooking_time': 25, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1547592166-23ac45744acd?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Rice', Decimal('200'), 'g'), ('Moong Dal', Decimal('100'), 'g'), ('Ghee', Decimal('20'), 'g'), ('Turmeric', Decimal('1'), 'tsp')],
                'instructions': 'Cook rice and lentils together with ghee and mild spices until soft.'
            },
            {
                'name': 'Vegetable Khichdi', 'region': 'India', 'category': 'Quick Meals', 'is_vegetarian': True,
                'description': 'Khichdi enriched with seasonal vegetables.',
                'preparation_time': 15, 'cooking_time': 25, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1547592166-23ac45744acd?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Rice', Decimal('200'), 'g'), ('Moong Dal', Decimal('100'), 'g'), ('Carrot', Decimal('100'), 'g'), ('Peas', Decimal('100'), 'g'), ('Ghee', Decimal('20'), 'g')],
                'instructions': 'Cook the rice, lentils, and vegetables together until soft and hearty.'
            },
            {
                'name': 'Egg Fried Rice', 'region': 'India', 'category': 'Quick Meals', 'is_vegetarian': False,
                'description': 'Fried rice with scrambled eggs and vegetables.',
                'preparation_time': 15, 'cooking_time': 20, 'default_servings': 3,
                'image': 'https://images.unsplash.com/photo-1512058564366-18510be2db19?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Rice', Decimal('300'), 'g'), ('Egg', Decimal('2'), 'pieces'), ('Carrot', Decimal('100'), 'g'), ('Onion', Decimal('1'), 'pieces'), ('Soy Sauce', Decimal('10'), 'ml')],
                'instructions': 'Scramble eggs, stir-fry vegetables, and fold into cooked rice with seasoning.'
            },
            {
                'name': 'Vegetable Curry', 'region': 'India', 'category': 'Curries', 'is_vegetarian': True,
                'description': 'A simple and dependable mixed vegetable curry.',
                'preparation_time': 15, 'cooking_time': 25, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Potato', Decimal('200'), 'g'), ('Carrot', Decimal('100'), 'g'), ('Peas', Decimal('100'), 'g'), ('Tomato', Decimal('2'), 'pieces'), ('Onion', Decimal('1'), 'pieces')],
                'instructions': 'Cook onions and tomatoes, then add vegetables and simmer until soft.'
            },
            {
                'name': 'Mixed Vegetable Curry', 'region': 'India', 'category': 'Curries', 'is_vegetarian': True,
                'description': 'A hearty curry of assorted vegetables in a mild masala.',
                'preparation_time': 20, 'cooking_time': 30, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Potato', Decimal('200'), 'g'), ('Cauliflower', Decimal('200'), 'g'), ('Carrot', Decimal('100'), 'g'), ('Peas', Decimal('100'), 'g'), ('Tomato', Decimal('2'), 'pieces')],
                'instructions': 'Sauté vegetables and masala together until tender and aromatic.'
            },
            {
                'name': 'Egg Curry', 'region': 'India', 'category': 'Curries', 'is_vegetarian': False,
                'description': 'Boiled eggs simmered in a spiced onion-tomato gravy.',
                'preparation_time': 15, 'cooking_time': 25, 'default_servings': 3,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Egg', Decimal('4'), 'pieces'), ('Tomato', Decimal('2'), 'pieces'), ('Onion', Decimal('1'), 'pieces'), ('Ginger Garlic Paste', Decimal('20'), 'g'), ('Turmeric', Decimal('1'), 'tsp')],
                'instructions': 'Cook the masala, add boiled eggs, and simmer until the gravy thickens.'
            },
            {
                'name': 'Chicken Curry', 'region': 'India', 'category': 'Curries', 'is_vegetarian': False,
                'description': 'A simple everyday chicken curry with onion, tomato, and spices.',
                'preparation_time': 20, 'cooking_time': 30, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1547592166-23ac45744acd?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Chicken', Decimal('500'), 'g'), ('Onion', Decimal('2'), 'pieces'), ('Tomato', Decimal('2'), 'pieces'), ('Ginger Garlic Paste', Decimal('20'), 'g'), ('Turmeric', Decimal('1'), 'tsp')],
                'instructions': 'Brown the chicken, cook the masala, and simmer until the chicken is tender.'
            },
            {
                'name': 'Fish Curry', 'region': 'India', 'category': 'Curries', 'is_vegetarian': False,
                'description': 'A comforting curry with fish, tomato, and aromatic spices.',
                'preparation_time': 20, 'cooking_time': 25, 'default_servings': 3,
                'image': 'https://images.unsplash.com/photo-1519708227418-c8fd9a32b7a2?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Fish', Decimal('400'), 'g'), ('Tomato', Decimal('2'), 'pieces'), ('Onion', Decimal('1'), 'pieces'), ('Coconut Milk', Decimal('100'), 'ml'), ('Turmeric', Decimal('1'), 'tsp')],
                'instructions': 'Cook fish gently in a tomato and coconut gravy with balanced spices.'
            },
            {
                'name': 'Dal', 'region': 'India', 'category': 'Curries', 'is_vegetarian': True,
                'description': 'Everyday lentil curry made with spices and a simple tempering.',
                'preparation_time': 15, 'cooking_time': 25, 'default_servings': 4,
                'image': 'https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Yellow Lentils', Decimal('200'), 'g'), ('Tomato', Decimal('1'), 'pieces'), ('Onion', Decimal('1'), 'pieces'), ('Garlic', Decimal('5'), 'cloves'), ('Turmeric', Decimal('1'), 'tsp')],
                'instructions': 'Cook the lentils until soft, then finish with a tempering of garlic and spices.'
            },
            {
                'name': 'Rice with Dal', 'region': 'India', 'category': 'Rice', 'is_vegetarian': True,
                'description': 'A simple everyday staple of steamed rice and dal.',
                'preparation_time': 10, 'cooking_time': 20, 'default_servings': 2,
                'image': 'https://images.unsplash.com/photo-1547592166-23ac45744acd?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Rice', Decimal('200'), 'g'), ('Yellow Lentils', Decimal('150'), 'g'), ('Ghee', Decimal('20'), 'g'), ('Turmeric', Decimal('1'), 'tsp')],
                'instructions': 'Cook rice and dal separately and serve together with a drizzle of ghee.'
            },
            {
                'name': 'Rice with Sambar', 'region': 'South India', 'category': 'Rice', 'is_vegetarian': True,
                'description': 'A traditional comfort meal of rice and sambar.',
                'preparation_time': 15, 'cooking_time': 25, 'default_servings': 2,
                'image': 'https://images.unsplash.com/photo-1547592166-23ac45744acd?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Rice', Decimal('200'), 'g'), ('Sambar', Decimal('200'), 'ml'), ('Ghee', Decimal('20'), 'g'), ('Curry Leaves', Decimal('10'), 'g')],
                'instructions': 'Serve hot rice with a ladle of sambar and a touch of ghee.'
            },
            {
                'name': 'Rice with Rasam', 'region': 'South India', 'category': 'Rice', 'is_vegetarian': True,
                'description': 'Simple and comforting rice served with a hot rasam.',
                'preparation_time': 10, 'cooking_time': 20, 'default_servings': 2,
                'image': 'https://images.unsplash.com/photo-1547592166-23ac45744acd?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Rice', Decimal('200'), 'g'), ('Rasam', Decimal('200'), 'ml'), ('Ghee', Decimal('20'), 'g'), ('Cumin', Decimal('1'), 'tsp')],
                'instructions': 'Serve warm rice with rasam and a little ghee.'
            },
            {
                'name': 'Chapati with Curry', 'region': 'India', 'category': 'Breads', 'is_vegetarian': True,
                'description': 'A quick everyday meal of chapati and a vegetable curry.',
                'preparation_time': 15, 'cooking_time': 20, 'default_servings': 2,
                'image': 'https://images.unsplash.com/photo-1559847844-5315695dadae?auto=format&fit=crop&w=900&q=80',
                'ingredients': [('Chapati', Decimal('2'), 'pieces'), ('Vegetable Curry', Decimal('200'), 'ml'), ('Ghee', Decimal('20'), 'g')],
                'instructions': 'Serve the chapati hot with a bowl of vegetable curry.'
            },
        ]

        for recipe_data in recipes:
            recipe, created = Recipe.objects.get_or_create(
                name=recipe_data['name'],
                defaults={
                    'region': recipe_data['region'],
                    'category': recipe_data['category'],
                    'is_vegetarian': recipe_data['is_vegetarian'],
                    'description': recipe_data['description'],
                    'preparation_time': recipe_data['preparation_time'],
                    'cooking_time': recipe_data['cooking_time'],
                    'default_servings': recipe_data['default_servings'],
                    'image': recipe_data['image'],
                    'instructions': recipe_data['instructions'],
                },
            )
            if not created:
                recipe.region = recipe_data['region']
                recipe.category = recipe_data['category']
                recipe.is_vegetarian = recipe_data['is_vegetarian']
                recipe.description = recipe_data['description']
                recipe.preparation_time = recipe_data['preparation_time']
                recipe.cooking_time = recipe_data['cooking_time']
                recipe.default_servings = recipe_data['default_servings']
                recipe.image = recipe_data['image']
                recipe.instructions = recipe_data['instructions']
                recipe.save()

            recipe.ingredients.all().delete()
            for ingredient_name, quantity, unit in recipe_data['ingredients']:
                RecipeIngredient.objects.create(
                    recipe=recipe,
                    ingredient_name=ingredient_name,
                    quantity=quantity,
                    unit=unit,
                )

            self.stdout.write(self.style.SUCCESS(f'Loaded recipe: {recipe.name}'))

        self.stdout.write(self.style.SUCCESS(f'Successfully loaded {Recipe.objects.count()} recipes into the database.'))

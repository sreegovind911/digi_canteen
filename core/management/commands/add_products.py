from django.core.management.base import BaseCommand
from core.models import Product, Category

class Command(BaseCommand):
    help = 'Adds 15 new products to the database'

    def handle(self, *args, **kwargs):
        # Create categories if they don't exist
        dog_category, _ = Category.objects.get_or_create(name='Dogs')
        cat_category, _ = Category.objects.get_or_create(name='Cats')

        products = [
            # Dog products
            {'name': 'Golden Retriever Puppy', 'description': 'Friendly and intelligent family dog.', 'price': 1200.00, 'stock_quantity': 5, 'category': dog_category},
            {'name': 'German Shepherd Puppy', 'description': 'Confident and courageous, a great guard dog.', 'price': 1100.00, 'stock_quantity': 4, 'category': dog_category},
            {'name': 'French Bulldog Puppy', 'description': 'Playful and adaptable, perfect for apartment living.', 'price': 2500.00, 'stock_quantity': 3, 'category': dog_category},
            {'name': 'Siberian Husky Puppy', 'description': 'Energetic and adventurous, loves the outdoors.', 'price': 1500.00, 'stock_quantity': 6, 'category': dog_category},
            {'name': 'Poodle Puppy', 'description': 'Hypoallergenic and highly intelligent.', 'price': 1800.00, 'stock_quantity': 5, 'category': dog_category},
            {'name': 'Beagle Puppy', 'description': 'Curious and friendly, a great companion.', 'price': 800.00, 'stock_quantity': 7, 'category': dog_category},
            {'name': 'Dachshund Puppy', 'description': 'Playful and stubborn, with a big personality.', 'price': 900.00, 'stock_quantity': 6, 'category': dog_category},

            # Cat products
            {'name': 'Siamese Kitten', 'description': 'Vocal and affectionate, a true companion.', 'price': 700.00, 'stock_quantity': 8, 'category': cat_category},
            {'name': 'Persian Kitten', 'description': 'Calm and quiet, with a luxurious coat.', 'price': 1000.00, 'stock_quantity': 5, 'category': cat_category},
            {'name': 'Maine Coon Kitten', 'description': 'Gentle giants, known for their large size.', 'price': 1200.00, 'stock_quantity': 4, 'category': cat_category},
            {'name': 'Bengal Kitten', 'description': 'Active and playful, with a wild look.', 'price': 2000.00, 'stock_quantity': 3, 'category': cat_category},
            {'name': 'Sphynx Kitten', 'description': 'Hairless and affectionate, a unique companion.', 'price': 2200.00, 'stock_quantity': 2, 'category': cat_category},
            {'name': 'Ragdoll Kitten', 'description': 'Docile and gentle, loves to be held.', 'price': 1300.00, 'stock_quantity': 6, 'category': cat_category},
            {'name': 'British Shorthair Kitten', 'description': 'Easygoing and independent, a classic choice.', 'price': 1100.00, 'stock_quantity': 5, 'category': cat_category},
            {'name': 'Scottish Fold Kitten', 'description': 'Sweet-tempered and playful, with folded ears.', 'price': 1600.00, 'stock_quantity': 4, 'category': cat_category},
        ]

        for product_data in products:
            Product.objects.create(**product_data)

        self.stdout.write(self.style.SUCCESS('Successfully added 15 new products.'))

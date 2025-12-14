import os
from django.core.management.base import BaseCommand
from django.conf import settings
from core.models import Product, Category

class Command(BaseCommand):
    help = 'Creates products based on images in the media/products folder.'

    def handle(self, *args, **kwargs):
        image_dir = os.path.join(settings.MEDIA_ROOT, 'products')
        
        # Create categories if they don't exist
        dog_category, _ = Category.objects.get_or_create(name='Dogs')
        cat_category, _ = Category.objects.get_or_create(name='Cats')

        for filename in os.listdir(image_dir):
            if filename.lower().endswith(('.jpg', '.jpeg', '.png')):
                product_name = os.path.splitext(filename)[0]
                
                # Determine category based on name
                if 'dog' in product_name.lower() or 'puppy' in product_name.lower() or 'labrador' in product_name.lower() or 'shepherd' in product_name.lower() or 'beagle' in product_name.lower() or 'poodle' in product_name.lower() or 'dachshund' in product_name.lower() or 'husky' in product_name.lower() or 'golden' in product_name.lower():
                    category = dog_category
                elif 'cat' in product_name.lower() or 'kitten' in product_name.lower() or 'siamese' in product_name.lower() or 'persian' in product_name.lower() or 'maine coon' in product_name.lower() or 'bengal' in product_name.lower() or 'sphynx' in product_name.lower() or 'ragdoll' in product_name.lower() or 'british shorthair' in product_name.lower() or 'scottish fold' in product_name.lower():
                    category = cat_category
                else:
                    # Default to a generic category or skip if not clearly a dog/cat
                    self.stdout.write(self.style.WARNING(f'Skipping {product_name}: Category not determined.'))
                    continue

                # Create or get the product
                product, created = Product.objects.get_or_create(
                    name=product_name,
                    defaults={
                        'description': f'A lovely {product_name.lower()} for your home.',
                        'price': 500.00, # Placeholder price
                        'stock_quantity': 10, # Placeholder stock
                        'category': category,
                        'image': os.path.join('products', filename) # Link the image
                    }
                )

                if created:
                    self.stdout.write(self.style.SUCCESS(f'Created product: {product.name} with image {filename}'))
                else:
                    # If product already exists, ensure image is linked
                    if not product.image or product.image.name != os.path.join('products', filename):
                        product.image = os.path.join('products', filename)
                        product.save()
                        self.stdout.write(self.style.SUCCESS(f'Updated image for existing product: {product.name} to {filename}'))
                    else:
                        self.stdout.write(self.style.WARNING(f'Product {product.name} already exists and image is linked.'))

        self.stdout.write(self.style.SUCCESS('Product creation from images complete.'))

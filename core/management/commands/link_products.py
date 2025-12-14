import os
from django.core.management.base import BaseCommand
from django.conf import settings
from core.models import Product

class Command(BaseCommand):
    help = 'Links product images to their corresponding products in the database'

    def handle(self, *args, **kwargs):
        image_dir = os.path.join(settings.MEDIA_ROOT, 'products')
        for filename in os.listdir(image_dir):
            if filename.endswith(('.jpg', '.jpeg', '.png')):
                product_name = os.path.splitext(filename)[0]
                try:
                    product = Product.objects.get(name=product_name)
                    product.image = os.path.join('products', filename)
                    product.save()
                    self.stdout.write(self.style.SUCCESS(f'Successfully linked {filename} to {product.name}'))
                except Product.DoesNotExist:
                    self.stdout.write(self.style.WARNING(f'Product with name {product_name} not found'))

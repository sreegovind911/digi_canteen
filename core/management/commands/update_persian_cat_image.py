from django.core.management.base import BaseCommand
from core.models import Product

class Command(BaseCommand):
    help = 'Updates the image for the Persian Kitten product.'

    def handle(self, *args, **kwargs):
        try:
            product = Product.objects.get(name='Persian Kitten')
            product.image = 'products/Cat.jpg'
            product.save()
            self.stdout.write(self.style.SUCCESS('Successfully updated the image for Persian Kitten.'))
        except Product.DoesNotExist:
            self.stdout.write(self.style.WARNING('Product with name "Persian Kitten" not found.'))

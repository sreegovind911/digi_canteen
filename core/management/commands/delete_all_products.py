from django.core.management.base import BaseCommand
from core.models import Product

class Command(BaseCommand):
    help = 'Deletes all products from the database.'

    def handle(self, *args, **kwargs):
        count = Product.objects.all().count()
        Product.objects.all().delete()
        self.stdout.write(self.style.SUCCESS(f'Successfully deleted {count} products.'))

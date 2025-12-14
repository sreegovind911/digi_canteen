from django.core.management.base import BaseCommand
from core.models import User, Category, Product, Order, OrderItem, Review
from django.contrib.auth.hashers import make_password

class Command(BaseCommand):
    help = 'Seeds the database with sample data.'

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('Seeding database...'))

        # Clear existing data (optional, for fresh seeding)
        Category.objects.all().delete()
        Product.objects.all().delete()
        Order.objects.all().delete()
        Review.objects.all().delete()

        # Create Users (assuming superuser already exists)
        staff_user1 = User.objects.create(username='staff1', email='staff1@example.com', password=make_password('staffpass'), role='staff', is_staff=True)
        User.objects.create(username='staff2', email='staff2@example.com', password=make_password('staffpass'), role='staff', is_staff=True)
        User.objects.create(username='staff3', email='staff3@example.com', password=make_password('staffpass'), role='staff', is_staff=True)
        User.objects.create(username='staff4', email='staff4@example.com', password=make_password('staffpass'), role='staff', is_staff=True)
        User.objects.create(username='staff5', email='staff5@example.com', password=make_password('staffpass'), role='staff', is_staff=True)

        customer_user1 = User.objects.create(username='customer1', email='customer1@example.com', password=make_password('custpass'), role='customer')
        customer_user2 = User.objects.create(username='customer2', email='customer2@example.com', password=make_password('custpass'), role='customer')

        self.stdout.write(self.style.SUCCESS('Created users.'))

        # Create Categories
        dogs_cat = Category.objects.create(name='Dogs')
        cats_cat = Category.objects.create(name='Cats')
        food_cat = Category.objects.create(name='Food')
        accessories_cat = Category.objects.create(name='Accessories')
        medicines_cat = Category.objects.create(name='Medicines')

        self.stdout.write(self.style.SUCCESS('Created categories.'))

        # Create Products
        product1 = Product.objects.create(name='Labrador Puppy', description='Friendly and playful Labrador puppy.', price=500.00, stock_quantity=5, category=dogs_cat)
        product2 = Product.objects.create(name='Persian Cat', description='Elegant Persian cat, very affectionate.', price=700.00, stock_quantity=3, category=cats_cat)
        product3 = Product.objects.create(name='Premium Dog Food 10kg', description='High-quality dog food for all breeds.', price=45.50, stock_quantity=100, category=food_cat)
        product4 = Product.objects.create(name='Catnip Toy', description='Interactive toy filled with organic catnip.', price=12.00, stock_quantity=200, category=accessories_cat)
        product5 = Product.objects.create(name='Flea & Tick Medication', description='Effective treatment for fleas and ticks.', price=25.00, stock_quantity=50, category=medicines_cat)

        self.stdout.write(self.style.SUCCESS('Created products.'))

        # Create Orders
        order1 = Order.objects.create(customer=customer_user1, status='Completed')
        OrderItem.objects.create(order=order1, product=product1, quantity=1, price=product1.price)
        OrderItem.objects.create(order=order1, product=product3, quantity=2, price=product3.price)

        order2 = Order.objects.create(customer=customer_user2, status='Pending')
        OrderItem.objects.create(order=order2, product=product2, quantity=1, price=product2.price)
        OrderItem.objects.create(order=order2, product=product4, quantity=3, price=product4.price)

        order3 = Order.objects.create(customer=customer_user1, status='Shipped')
        OrderItem.objects.create(order=order3, product=product5, quantity=1, price=product5.price)

        self.stdout.write(self.style.SUCCESS('Created orders.'))

        # Create Reviews
        Review.objects.create(product=product1, user=customer_user1, rating=5, comment='My new puppy is amazing!')
        Review.objects.create(product=product3, user=customer_user2, rating=4, comment='My dog loves this food.')

        self.stdout.write(self.style.SUCCESS('Created reviews.'))

        self.stdout.write(self.style.SUCCESS('Database seeding complete!'))
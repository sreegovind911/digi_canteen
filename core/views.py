from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import login, authenticate
from django.contrib.auth.views import LoginView, LogoutView
from django.urls import reverse_lazy
from django.contrib.auth.decorators import login_required
from .models import Product, Cart, CartItem, Order, OrderItem, Review, ActivityLog, Category
from .forms import CustomerSignUpForm, UserUpdateForm
from django.db import transaction
from .decorators import admin_required, staff_required
from datetime import date
from .emails import send_order_confirmation_email
from django.db.models import Sum, Q

class CustomerLoginView(LoginView):
    template_name = 'core/customer_login.html'
    redirect_authenticated_user = True

    def get_success_url(self):
        return reverse_lazy('product_listing')

class StaffLoginView(LoginView):
    template_name = 'core/staff_login.html'
    redirect_authenticated_user = True

    def get_success_url(self):
        return reverse_lazy('staff_dashboard')

class AdminLoginView(LoginView):
    template_name = 'core/admin_login.html'
    redirect_authenticated_user = True

    def get_success_url(self):
        return reverse_lazy('admin_dashboard')

def home_page(request):
    return render(request, 'core/anipat_home.html')

def product_listing_view(request):
    products = Product.objects.all()
    categories = Category.objects.all()

    query = request.GET.get('q')
    category_id = request.GET.get('category')

    if query:
        products = products.filter(Q(name__icontains=query) | Q(description__icontains=query))
    if category_id:
        products = products.filter(category__id=category_id)

    return render(request, 'core/product_listing.html', {'products': products, 'categories': categories, 'selected_category': category_id, 'query': query})

def register(request):
    if request.method == 'POST':
        form = CustomerSignUpForm(request.POST)
        print(f"Form received: {request.POST}") # Debugging
        if form.is_valid():
            print("Form is valid!") # Debugging
            user = form.save()
            login(request, user)
            messages.success(request, 'Registration successful!')
            return redirect('product_listing') # Redirect to product listing after customer registration
        else:
            print(f"Form is NOT valid. Errors: {form.errors}") # Debugging
    else:
        form = CustomerSignUpForm()
    return render(request, 'core/register.html', {'form': form})

class CustomLogoutView(LogoutView):
    next_page = 'home_page'

@login_required
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    cart, created = Cart.objects.get_or_create(user=request.user)
    cart_item, created = CartItem.objects.get_or_create(cart=cart, product=product)
    if not created:
        cart_item.quantity += 1
        cart_item.save()
    return redirect('cart_detail')

@login_required
def cart_detail(request):
    cart, created = Cart.objects.get_or_create(user=request.user)
    return render(request, 'core/cart.html', {'cart': cart})

@login_required
def update_cart_item(request, item_id):
    cart_item = get_object_or_404(CartItem, id=item_id, cart__user=request.user)
    if request.method == 'POST':
        quantity = int(request.POST.get('quantity', 1))
        if quantity > 0:
            cart_item.quantity = quantity
            cart_item.save()
        else:
            cart_item.delete()
    return redirect('cart_detail')

@login_required
def remove_from_cart(request, item_id):
    cart_item = get_object_or_404(CartItem, id=item_id, cart__user=request.user)
    cart_item.delete()
    return redirect('cart_detail')

@login_required
def place_order(request):
    cart = get_object_or_404(Cart, user=request.user)
    if not cart.items.exists():
        return redirect('cart_detail') # Cannot place an empty order

    with transaction.atomic():
        order = Order.objects.create(customer=request.user)
        for item in cart.items.all():
            OrderItem.objects.create(
                order=order,
                product=item.product,
                quantity=item.quantity,
                price=item.product.price
            )
            # Optionally, reduce stock quantity here
            item.product.stock_quantity -= item.quantity
            item.product.save()
        cart.items.all().delete() # Clear the cart

    send_order_confirmation_email(order) # Send email after order is placed

    return redirect('order_success', order_id=order.id)

def order_success(request, order_id):
    order = get_object_or_404(Order, id=order_id, customer=request.user)
    return render(request, 'core/order_success.html', {'order': order})

@login_required
def order_history(request):
    orders = Order.objects.filter(customer=request.user).order_by('-created_at')
    return render(request, 'core/order_history.html', {'orders': orders})

@login_required
def order_detail(request, order_id):
    order = get_object_or_404(Order, id=order_id, customer=request.user)
    return render(request, 'core/order_detail.html', {'order': order})

def product_detail(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    reviews = Review.objects.filter(product=product).order_by('-created_at')
    return render(request, 'core/product_detail.html', {'product': product, 'reviews': reviews})

@login_required
def submit_review(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    if request.method == 'POST':
        rating = request.POST.get('rating')
        comment = request.POST.get('comment')
        if rating and comment:
            Review.objects.create(product=product, user=request.user, rating=rating, comment=comment)
    return redirect('product_detail', product_id=product.id)

@admin_required
def admin_dashboard(request):
    today = date.today()
    daily_sales = Order.objects.filter(created_at__date=today, status='Completed')
    total_daily_sales = sum(item.price * item.quantity for order in daily_sales for item in order.items.all())

    low_stock_products = Product.objects.filter(stock_quantity__lt=10) # Example threshold
    recent_activity = ActivityLog.objects.order_by('-timestamp')[:10] # Last 10 activities

    context = {
        'total_daily_sales': total_daily_sales,
        'low_stock_products': low_stock_products,
        'recent_activity': recent_activity,
    }
    return render(request, 'core/admin_dashboard.html', context)

@staff_required
def staff_dashboard(request):
    pending_orders = Order.objects.filter(status='Pending').order_by('-created_at')
    low_stock_products = Product.objects.filter(stock_quantity__lt=10) # Example threshold

    context = {
        'pending_orders': pending_orders,
        'low_stock_products': low_stock_products,
    }
    return render(request, 'core/staff_dashboard.html', context)

@staff_required
def order_list(request):
    orders = Order.objects.all().order_by('-created_at')
    return render(request, 'core/order_list.html', {'orders': orders})

@staff_required
def change_order_status(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    if request.method == 'POST':
        new_status = request.POST.get('status')
        if new_status in [choice[0] for choice in Order.STATUS_CHOICES]:
            order.status = new_status
            order.save()
            ActivityLog.objects.create(user=request.user, action=f'Changed order {order.id} status to {new_status}')
    return redirect('order_list')

@staff_required
def order_detail_staff(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    return render(request, 'core/order_detail_staff.html', {'order': order})

@admin_required
def top_selling_products(request):
    top_products = Product.objects.annotate(total_sold=Sum('orderitem__quantity')).order_by('-total_sold')[:5] # Top 5
    return render(request, 'core/top_selling_products.html', {'top_products': top_products})

@login_required
def profile(request):
    if request.method == 'POST':
        form = UserUpdateForm(request.POST, instance=request.user)
        if form.is_valid():
            form.save()
            return redirect('profile')
    else:
        form = UserUpdateForm(instance=request.user)
    return render(request, 'core/profile.html', {'form': form})

@staff_required
def restock_product(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    if request.method == 'POST':
        quantity = int(request.POST.get('quantity', 0))
        if quantity > 0:
            product.stock_quantity += quantity
            product.save()
            ActivityLog.objects.create(user=request.user, action=f'Restocked {product.name} with {quantity} units.')
    return redirect('staff_dashboard')

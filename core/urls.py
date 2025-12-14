from django.urls import path
from . import views
from .views import CustomerLoginView, StaffLoginView, AdminLoginView, CustomLogoutView

urlpatterns = [
    path('', views.home_page, name='home_page'),
    path('products/', views.product_listing_view, name='product_listing'),
    path('register/', views.register, name='register'),
    path('customer/login/', CustomerLoginView.as_view(), name='customer_login'),
    path('staff/login/', StaffLoginView.as_view(), name='staff_login'),
    path('admin/login/', AdminLoginView.as_view(), name='admin_login'),
    path('logout/', CustomLogoutView.as_view(), name='logout'),
    path('add_to_cart/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('cart/', views.cart_detail, name='cart_detail'),
    path('update_cart_item/<int:item_id>/', views.update_cart_item, name='update_cart_item'),
    path('remove_from_cart/<int:item_id>/', views.remove_from_cart, name='remove_from_cart'),
    path('place_order/', views.place_order, name='place_order'),
    path('order_success/<int:order_id>/', views.order_success, name='order_success'),
    path('order_history/', views.order_history, name='order_history'),
    path('order/<int:order_id>/', views.order_detail, name='order_detail'),
    path('products/<int:product_id>/', views.product_detail, name='product_detail'),
    path('products/<int:product_id>/review/', views.submit_review, name='submit_review'),
    path('admin_dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('staff_dashboard/', views.staff_dashboard, name='staff_dashboard'),
    path('orders/', views.order_list, name='order_list'),
    path('orders/<int:order_id>/change_status/', views.change_order_status, name='change_order_status'),
    path('orders/<int:order_id>/', views.order_detail_staff, name='order_detail_staff'),
    path('reports/top_selling/', views.top_selling_products, name='top_selling_products'),
    path('profile/', views.profile, name='profile'),
    path('restock_product/<int:product_id>/', views.restock_product, name='restock_product'),
]
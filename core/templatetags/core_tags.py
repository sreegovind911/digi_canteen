from django import template
from decimal import Decimal

register = template.Library()

@register.filter
def mul(value, arg):
    try:
        return value * Decimal(str(arg))
    except:
        return value * arg

@register.filter
def sum_cart_total(cart_items):
    total = Decimal('0.00')
    for item in cart_items:
        total += item.product.price * item.quantity
    return total
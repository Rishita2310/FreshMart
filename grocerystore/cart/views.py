from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required

from products.models import Product
from .cart import Cart
from orders.models import Order, OrderItem


def cart_detail(request):
    cart = Cart(request)
    return render(request, 'cart/cart_detail.html', {'cart': cart})


def cart_add(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    cart.add(product)
    return redirect('cart_detail')


def cart_decrease(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    cart.decrease(product)
    return redirect('cart_detail')


def cart_remove(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    cart.remove(product)
    return redirect('cart_detail')


@login_required
def checkout(request):
    cart = Cart(request)

    if not cart.cart:
        return redirect('product_list')

    order = Order.objects.create(
        user=request.user,
        total_price=cart.get_total_price()
    )

    for item in cart.cart.values():
        OrderItem.objects.create(
            order=order,
            product_name=item['name'],
            price=item['price'],
            quantity=item['quantity']
        )

    cart.clear()

    return render(request, 'cart/checkout_success.html', {'order': order})

from django.shortcuts import render, redirect
from .cart import Cart


def payment(request):
    cart = Cart(request)

    if not cart.cart:
        return redirect('product_list')

    return render(request, 'cart/payment.html', {
        'cart': cart
    })
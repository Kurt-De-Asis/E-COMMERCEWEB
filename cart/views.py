from django.shortcuts import render, redirect, get_object_or_404
from shop.models import Product
from .cart import Cart

def cart_add(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    cart.add(product=product, quantity=1)
    return redirect('cart_detail')

def cart_remove(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    cart.remove(product)
    return redirect('cart_detail')

def cart_detail(request):
    cart = Cart(request)
    return render(request, 'cart/detail.html', {'cart': cart})

def checkout(request):
    cart = Cart(request)
    if request.method == "POST":
        # Example: clear cart after fake checkout
        cart.clear()
        return render(request, 'cart/checkout_success.html')
    return render(request, 'cart/checkout.html', {'cart': cart})


# Create your views here.

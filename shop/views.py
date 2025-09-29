from django.shortcuts import render, redirect, get_object_or_404
from .models import Product
from .cart import Cart


def cart_add(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    cart.add(product=product, quantity=1)
    return redirect("cart_detail")

def cart_remove(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    cart.remove(product)
    return redirect("cart_detail")

def cart_detail(request):
    cart = Cart(request)
    return render(request, "shop/cart.html", {"cart": cart})

def checkout(request):
    cart = Cart(request)
    if request.method == "POST":
        cart.clear()
        return render(request, "shop/checkout_success.html")  # ✅ typo fixed
    return render(request, "shop/checkout.html", {"cart": cart})

def home(request):
    products = Product.objects.all()[:8]
    return render(request, "shop/home.html", {"products": products})

def product_list(request):
    products = Product.objects.all()
    return render(request, "shop/product_list.html", {"products": products})

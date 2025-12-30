from django.shortcuts import render, redirect
from .models import Product


# 🏠 Home Page + AI Recommendation
def home(request):
    products = Product.objects.all()
    cart = request.session.get('cart', {})

    # 🤖 AI Recommendation Logic
    if cart:
        # Last added product
        last_product_id = list(cart.keys())[-1]
        last_product = Product.objects.get(id=last_product_id)

        # Recommend similar products (same category)
        recommended = Product.objects.filter(
            category=last_product.category
        ).exclude(id=last_product.id)[:4]
    else:
        # Cold start → random products
        recommended = Product.objects.order_by('?')[:4]

    return render(request, 'home.html', {
        'products': products,
        'recommended': recommended
    })


# ➕ Add to Cart
def add_to_cart(request, product_id):
    cart = request.session.get('cart', {})
    cart[str(product_id)] = cart.get(str(product_id), 0) + 1
    request.session['cart'] = cart

    return redirect('home')


# 🛒 View Cart
def cart_view(request):
    cart = request.session.get('cart', {})
    cart_items = []
    grand_total = 0

    for product_id, qty in cart.items():
        product = Product.objects.get(id=product_id)
        total = product.price * qty
        grand_total += total

        cart_items.append({
            'product': product,
            'quantity': qty,
            'total': total
        })

    return render(request, 'cart.html', {
        'cart_items': cart_items,
        'grand_total': grand_total
    })


# ❌ Remove from Cart
def remove_from_cart(request, product_id):
    cart = request.session.get('cart', {})
    cart.pop(str(product_id), None)
    request.session['cart'] = cart

    return redirect('cart')


# 💳 Checkout Page
def checkout(request):
    cart = request.session.get('cart', {})
    cart_items = []
    grand_total = 0

    for product_id, qty in cart.items():
        product = Product.objects.get(id=product_id)
        subtotal = product.price * qty
        grand_total += subtotal

        cart_items.append({
            'product': product,
            'quantity': qty,
            'subtotal': subtotal
        })

    # Dummy payment success
    if request.method == 'POST':
        request.session['cart'] = {}  # clear cart
        return render(request, 'order_success.html')

    return render(request, 'checkout.html', {
        'cart_items': cart_items,
        'grand_total': grand_total
    })

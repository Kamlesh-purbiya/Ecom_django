from django.shortcuts import render, get_object_or_404, redirect
from .models import Product, Category
from .models import Order


# Home page
def home(request):
    products = Product.objects.all()
    return render(request, 'store/home.html', {
        'products': products
    })

# Product detail
def product_detail(request, id):
    product = get_object_or_404(Product, id=id)
    return render(request, 'store/product_detail.html', {
        'product': product
    })

# Category products
def category_products(request, id):
    category = get_object_or_404(Category, id=id)
    products = Product.objects.filter(category=category)

    return render(request, 'store/home.html', {
        'products': products,
        'selected_category': category
    })

#  CART VIEW
def cart(request):
    cart = request.session.get('cart', {})
    total = sum(item['price'] * item['qty'] for item in cart.values())

    return render(request, 'store/cart.html', {  
        'cart': cart,
        'total': total
    })

# Add to cart
def add_to_cart(request, id):
    product = get_object_or_404(Product, id=id)
    cart = request.session.get('cart', {})

    if str(id) in cart:
        cart[str(id)]['qty'] += 1
    else:
        cart[str(id)] = {
            'name': product.name,
            'price': product.price,
            'qty': 1,
            'image': product.image.url if product.image else ''
        }

    request.session['cart'] = cart
    return redirect('home')
    # return redirect("request.META.get('HTTP_REFERER', '/'")


# Remove item
def remove_from_cart(request, id):
    cart = request.session.get('cart', {})
    if str(id) in cart:
        del cart[str(id)]
        request.session['cart'] = cart
    return redirect('cart')

# Increase quantity
def increase_qty(request, id):
    cart = request.session.get('cart', {})
    if str(id) in cart:
        cart[str(id)]['qty'] += 1
    request.session['cart'] = cart
    return redirect('cart')

# Decrease quantity
def decrease_qty(request, id):
    cart = request.session.get('cart', {})
    if str(id) in cart:
        if cart[str(id)]['qty'] > 1:
            cart[str(id)]['qty'] -= 1
        else:
            del cart[str(id)]
    request.session['cart'] = cart
    return redirect('cart')


#Check Out View
def checkout(request):
    cart = request.session.get('cart', {})
    total = sum(item['price'] * item['qty'] for item in cart.values())

    if request.method == "POST":
        name = request.POST.get('name')
        phone = request.POST.get('phone')
        address = request.POST.get('address')

        Order.objects.create(
            name=name,
            phone=phone,
            address=address,
            total_amount=total
        )

        request.session['cart'] = {}  # clear cart
        return redirect('order_success')

    return render(request, 'store/checkout.html', {'total': total})

#success View
def order_success(request):
    return render(request, 'store/order_success.html')

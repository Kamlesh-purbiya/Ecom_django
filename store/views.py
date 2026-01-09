from django.shortcuts import render, get_object_or_404, redirect
from .models import Product, Category
from .models import Order
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.decorators import login_required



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
@login_required(login_url='login')
def checkout(request):
    cart = request.session.get('cart', {})
    total = sum(item['price'] * item['qty'] for item in cart.values())

    if request.method == "POST":
        # yaha baad me Order model save karenge
        request.session['cart'] = {}  # cart clear
        return redirect('order_success')

    return render(request, 'store/checkout.html', {
        'cart': cart,
        'total': total
    })

def order_success(request):
    # cart clear after order
    request.session['cart'] = {}
    return render(request, 'store/order_success.html')

#Login
def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, "Invalid username or password")

    return render(request, "store/login.html")


#Register
def register_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        password2 = request.POST.get("password2")

        if password != password2:
            messages.error(request, "Passwords do not match")
            return redirect('register')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect('register')

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )
        login(request, user)
        return redirect('home')

    return render(request, "store/register.html")


#Logout

def logout_view(request):
    logout(request)
    return redirect('login')

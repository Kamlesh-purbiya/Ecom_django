from django.urls import path
from store.views import *

urlpatterns = [
    path('',home, name='home' ),
    path('product/<int:id>/', product_detail, name='product_detail'),
    path('category/<int:id>/', category_products, name='category_products'),
    path('cart/',cart, name='cart'),
    path('add-to-cart/<int:id>/', add_to_cart, name='add_to_cart'),
    path('remove-from-cart/<int:id>/', remove_from_cart, name='remove_from_cart'),
    path('increase/<int:id>/', increase_qty, name='increase_qty'),
    path('decrease/<int:id>/', decrease_qty, name='decrease_qty'),
    path('checkout/', checkout, name='checkout'),
    path('order-success/', order_success, name='order_success'),
    path('login/', login_view, name='login'),
    path('register/', register_view, name='register'),
    path('logout/', logout_view, name='logout'),

]

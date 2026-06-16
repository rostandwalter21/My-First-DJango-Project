from django.urls import path
from .views import *

urlpatterns = [

    path(
        'add_to_cart/<int:product_id>/',
        add_to_cart,
        name='add_to_cart'
    ),
    path(
    'cart/',
    cart_view,
    name='cart'
),
    path(
    'remove_cart/<int:id>/',
    remove_cart_item,
    name='remove_cart_item'
),
    path(
    'borrow-cart/',
    borrow_cart,
    name='borrow_cart'
),

]
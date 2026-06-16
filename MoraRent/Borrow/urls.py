from django.urls import path
from .views import *

urlpatterns = [
    path('',Borrow_view),
    path('borrow/<int:product_id>',create_borrow, name='create_borrow'),
    path('return_product/<int:product_id>',return_product, name='return_product'),
]
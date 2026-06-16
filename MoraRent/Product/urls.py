from django.urls import path
from .views import *

urlpatterns = [
    path('product/',product_view,name='product_view'),
    
    path('add_product/',add_product,name='add_product'),
    path('read/<int:id>/',read_product,name='read_product'),
    path('product_update_details/<int:id>/',product_update,name='product_update'),
    path('delete_product_details/<int:id>/', product_delete,name='product_delete'),
    
    path('admin-products/',admin_products,name='admin_products'),
    path('approve-product/<int:product_id>/',approve_product,name='approve_product'),
    path('reject-product/<int:product_id>/',reject_product,name='reject_product'
),
]
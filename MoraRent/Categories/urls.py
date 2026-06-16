from django.urls import path
from .views import *

urlpatterns = [
    path('category/',category,name='category'),  
    path('add/',add_cat,name='add_cat'),
    path('cat_update/<int:id>/',cat_update,name='cat_update'),
    path('delete_cat/<int:id>/', cat_delete,name='cat_delete'),
]
from django.urls import path
from .views import *

urlpatterns = [
    path('payment/<int:borrow_id>/',payment_view,name='payment'),
    path('borrow_detail/<int:id>/',borrow_detail,name='borrow_detail'),
    path(
    'group-payment/',
    group_payment,
    name='group_payment'
),
]
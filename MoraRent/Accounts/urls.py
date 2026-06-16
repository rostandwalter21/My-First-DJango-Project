from django.urls import path
from .views import *

urlpatterns = [
    path('profil/',profil_view, name='profil'),
    path('profil_update/',profil_update, name='profil_update'),
    path('product_borrow/',owner_payments, name='product_borrow'),
    path('profil_public/<int:id>/',profil_public, name='profil_public'),
    # path('accepte/<int:id>/',accept_borrow_product, name='accepte_borrow_product'),
    # path('reject/<int:id>/',reject_borrow_product, name='reject_borrow_product'),
    path(
    'owner-payments/',
    owner_payments,
    name='owner_payments'),
    path(
    'accept-group-payment/<int:payment_id>/',
    accept_group_payment,
    name='accept_group_payment'
),

path(
    'reject-group-payment/<int:payment_id>/',
    reject_group_payment,
    name='reject_group_payment'
),
]
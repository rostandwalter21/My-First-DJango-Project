from django.urls import path
from .views import *

urlpatterns = [
    # path('administration/', admin, name='admin'),
    path('admin_dashboard/', admin_dashboard, name='admin'),
    path('deconnexion/', logout_view, name='logout'),
    path('utilisateur/', utilisateur, name='utilisateur'),
    path('productadmin/', admin_product, name='admin_product'),
    # path('borrow_admin/', admin_borrow, name='admin_borrow'),
    path('accept/<int:id>/',accept_borrow, name='accept_borrow'),
    path('reject/<int:id>/',reject_borrow, name='reject_borrow'),
    path(
    'owner-payments/',
    owner_payments,
    name='owner_payments'
),
]

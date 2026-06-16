# Subscription/urls.py

from django.urls import path
from .views import *

urlpatterns = [

    path(
        'subscriptions/',
        subscriptions,
        name='subscriptions'
    ),

    path(
        'premium-payment/',
        premium_payment,
        name='premium_payment'
    ),
    path(
    'admin-subscriptions/',
    admin_subscriptions,
    name='admin_subscriptions'),
    path(
    'accept-subscription/<int:payment_id>/',
    accept_subscription,
    name='accept_subscription'
),

path(
    'reject-subscription/<int:payment_id>/',
    reject_subscription,
    name='reject_subscription'
),

]
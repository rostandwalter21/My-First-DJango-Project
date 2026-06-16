from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Subscription

from .forms import *
from .models import *
from django.shortcuts import *

from django.shortcuts import *
from .models import SubscriptionPayment, Subscription
from Product.models import Product
from datetime import timedelta
from django.utils import timezone

@login_required
def subscriptions(request):

    subscription = Subscription.objects.filter(
        user=request.user
    ).first()

    return render(
        request,
        'home.html',
        {
            'subscription': subscription
        }
    )
    
@login_required
def premium_payment(request):
    
    existing_payment = SubscriptionPayment.objects.filter(user=request.user,status='pending').exists()
    
    if existing_payment:
        return redirect('subscriptions')

    if request.method == "POST":

        form = SubscriptionPaymentForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            payment = form.save(
                commit=False
            )

            payment.user = request.user

            payment.plan = 'premium'

            payment.amount = 10000

            payment.save()

            return redirect(
                'subscriptions'
            )

    else:

        form = SubscriptionPaymentForm()

    return render(
        request,
        'premium_payment.html',
        {
            'form': form
        }
    )
    
@login_required
def admin_subscriptions(request):

    if not request.user.is_superuser:
        return redirect('home')

    payments = SubscriptionPayment.objects.filter(
        status='pending'
    )

    return render(
        request,
        'admin_subscriptions.html',
        {
            'payments': payments
        }
    )
    
@login_required
def accept_subscription(
    request,
    payment_id
):

    if not request.user.is_superuser:
        return redirect('home')

    payment = get_object_or_404(
        SubscriptionPayment,
        id=payment_id
    )

    payment.status = 'verified'
    payment.save()

    subscription = Subscription.objects.filter(
        user=payment.user
    ).first()
    
    subscription.plan = payment.plan
    subscription.active = True
    subscription.start_date = timezone.now().date()
    subscription.end_date = (
    timezone.now().date()
    + timedelta(days=30))
    
    subscription.save()
    
    if payment.plan in ['premium', 'business']:
        Product.objects.filter(user=payment.user).update( is_featured=True)

    return redirect(
        'admin_subscriptions'
    )
    
@login_required
def reject_subscription(
    request,
    payment_id
):

    if not request.user.is_superuser:
        return redirect('home')

    payment = get_object_or_404(
        SubscriptionPayment,
        id=payment_id
    )

    payment.status = 'rejected'

    payment.save()
    
    Product.objects.filter(user=payment.user).update(is_featured=False)

    return redirect(
        'admin_subscriptions'
    )
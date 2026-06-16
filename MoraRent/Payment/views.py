from django.shortcuts import render, redirect
from .models import *
from .PaymentForms import *
from Borrow.models import Borrow
from django.contrib.auth.decorators import login_required
from .models import GroupPayment
from Borrow.models import Borrow


# Create your views here.
def payment_view(request,borrow_id):
    # payment = Payment.objects.all()
    borrow = Borrow.objects.filter(id=borrow_id).first()
    form = PaymentForm(request.POST, request.FILES)
    
    if form.is_valid():
        payment = form.save(commit=False)
        payment.borrow = borrow
        payment.amount = (borrow.total_price + borrow.caution_price)
        payment.save()
        return redirect('group_payment')
    return render(request, 'group_payment.html', {'form':form, 'borrow':borrow})

def verify_payment(request,payment_id):
    
    payment = Payment.objects.filter(id=payment_id).first()
    
    payment.status = 'verified'
    payment.save()
    borrow = payment.borrow
    borrow.status = 'active'
    borrow.save()
    product = borrow.product
    product.statut = 'loué'
    product.save()
    return redirect('admin')

def return_product(request, borrow_id):

    borrow = Borrow.objects.filter(id=borrow_id).first()
    borrow.status = 'returned'
    borrow.save()
    product = borrow.product
    product.statut = 'disponible'
    product.save()
    return redirect('admin')


def borrow_detail(request, id):
    
    borrow = Borrow.objects.filter(id=id,product__user=request.user).first()

    return render(
        request,
        'borrow_detail.html',
        {'borrow': borrow}
    )


@login_required
def group_payment(request):

    borrow_ids = request.session.get(
        'created_borrows',
        []
    )

    total_amount = request.session.get(
        'cart_total_price',
        0
    )

    borrows = Borrow.objects.filter(
        id__in=borrow_ids
    )

    owners = []

    for borrow in borrows:

        owner = borrow.product.user

        if owner not in owners:
            owners.append(owner)

    if request.method == "POST":

        form = GroupPaymentForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            payment = form.save(commit=False)

            payment.borrower = request.user
            payment.total_amount = total_amount

            payment.save()

            payment.borrows.set(borrows)

            return redirect('product_view')

    else:

        form = GroupPaymentForm()

    return render(
        request,
        'group_payment.html',
        {
            'form': form,
            'total_amount': total_amount,
            'borrows': borrows,
            'owners': owners,
        }
    )
from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import *
from .forms import *
from django.contrib import messages
from Borrow.models import *
from django.contrib.auth.decorators import login_required
from Payment.models import GroupPayment
from Product.models import Product
from Review.models import Review
from Subscription.models import Subscription

# Create your views here.
@login_required
def profil_view(request):

    profil = Profil.objects.filter(user=request.user).first()
    if not profil:
        return redirect('home')
    if profil.role == "admin":
        return redirect("admin")
    products = Product.objects.filter(user=profil.user)
    borrows = Borrow.objects.filter(borrower=profil.user)
    total_products = products.count()
    total_borrows = borrows.count() 
    reviews = Review.objects.filter(borrow__product__user=profil.user)
    total_reviews = reviews.count()
    average_rating = 0
    if total_reviews > 0:
        total_rating = 0
        for review in reviews:
            total_rating += review.rating
            average_rating = (total_rating /total_reviews)
    subscription = Subscription.objects.filter(
    user=profil.user).first()
    return render(request,'profil.html',
        {
            'profil': profil,
            'products': products,
            'borrows': borrows,
            'reviews':reviews,
            'average_rating': round(average_rating,1),
            'total_reviews': total_reviews,
            'total_products': total_products,
            'total_borrows': total_borrows,
            'subscription':subscription,
        })

@login_required
def profil_update(request):
    profils = Profil.objects.filter(user=request.user).first()
    if request.method == "POST":
        form = ProfilForm(request.POST, request.FILES, instance=profils)
        if form.is_valid():
            form.save()
            messages.success(request, "Successfully updated")
            return redirect('profil')
    else:
        form = ProfilForm(instance=profils)
    return render(request, 'form.html', {
        'form': form,
        'profils': profils
    })
    
def profil_public(request,id):
    profil = Profil.objects.filter(id=id).first()
    products = Product.objects.filter(user=profil.user)
    borrows = Borrow.objects.filter(borrower=profil.user)
    reviews = Review.objects.filter(borrow__product__user=profil.user)
    total_reviews = reviews.count()
    average_rating = 0
    subscription = Subscription.objects.filter(
    user=profil.user).first()
    if total_reviews > 0:
        total_rating = 0
        for review in reviews:
            total_rating += review.rating
            average_rating = (total_rating /total_reviews)
    return render(request,'profil.html',
        {
            'profil': profil,
            'products': products,
            'borrows': borrows,
            'reviews':reviews,
            'average_rating': round(average_rating,1),
            'total_reviews': total_reviews,
            'total_products': products.count(),
            'total_borrows': borrows.count(),
            'subscription':subscription,
        })
    
@login_required
def product_borrow(request):
    borrow = Borrow.objects.filter(product__user=request.user,status='PENDING')
    return render(request, 'product_borrow.html', {'borrow':borrow})

# def accept_borrow_product(request, id):
#     borrow = Borrow.objects.filter(id=id, product__user=request.user).first()
#     borrow.status = 'ACCEPTED'
#     borrow.save()
#     return redirect ('product_borrow')

# def reject_borrow_product(request, id):
#     borrow = Borrow.objects.filter(id=id,product__user=request.user).first()
#     borrow.status = 'REJECTED'
#     borrow.save()
#     return redirect ('product_borrow')

@login_required
def owner_payments(request):
    payments = GroupPayment.objects.filter(borrows__product__user=request.user).distinct()
    payment_data = []
    for payment in payments:
        owner_borrows = []
        owner_total = 0
        for borrow in payment.borrows.all():
            if borrow.product.user == request.user:
                total_receive = (
                    borrow.total_price +
                    borrow.product.caution_price
                )
                owner_total += total_receive
                owner_borrows.append({
                    'borrow': borrow,
                    'total_receive': total_receive
                })
        payment_data.append({
            'payment': payment,
            'owner_borrows': owner_borrows,
            'owner_total': owner_total
        })
    return render(request,'product_borrow.html',
        {
            'payment_data': payment_data
        }
    )
    
@login_required
def accept_group_payment(request, payment_id):
    payment = GroupPayment.objects.filter(id=payment_id).first()
    if not payment:
        return redirect('owner_payments')
    payment.status = 'verified'
    payment.save()
    for borrow in payment.borrows.all():
        borrow.status = 'ACCEPTED'
        borrow.save()
        borrow.product.statut = 'loué'
        borrow.product.save()
    return redirect('profil')

@login_required
def reject_group_payment(request, payment_id):
    payment = GroupPayment.objects.filter(id=payment_id).first()
    if not payment:
        return redirect('owner_payments')
    payment.status = 'rejected'
    payment.save()
    for borrow in payment.borrows.all():
        borrow.status = 'REJECTED'
        borrow.save()
    return redirect('profil')

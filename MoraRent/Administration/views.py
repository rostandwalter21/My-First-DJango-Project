from django.shortcuts import render, redirect
from django.contrib.auth import  logout as logout_user
from Accounts.models import *
from Product.models import *
from Borrow.models import *
from Accounts.context_processors import *
from django.shortcuts import get_object_or_404, redirect
from django.contrib.auth.models import User
from Product.models import Product
from datetime import date
from Payment.models import Payment

# Create your views here.
def admin(request):
    return render(request, 'admin.html')


def admin_dashboard(request):
    total_users = User.objects.count()
    total_products = Product.objects.count()
    new_users_today = User.objects.filter(date_joined__date=date.today()).count()
    total_borrows = Borrow.objects.count()
    pending_borrows = Borrow.objects.filter(status='PENDING').count()
    pending_payments = Payment.objects.filter(
    status='PENDING').count()
    
    return render(request,'admin.html',{'total_users': total_users,'total_products': total_products,'new_users_today': new_users_today,'total_borrows':total_borrows,'pending_borrows':pending_borrows,'pending_payments':pending_payments})

def logout_view(request):
    logout_user(request)
    return redirect('login')

def utilisateur(request):
    # users = User.objects.all()
    profil = Profil.objects.select_related('user')
    return render(request, 'utilisateur.html', {'profil':profil})

def admin_product(request):
    product = Product.objects.all()
    
    for products in product:
        products.statut_calcule = (
            "loué"
            if products.borrow_set.filter(status='ACCEPTED').exists()
            else "disponible"
        )
    return render(request, 'products.html', {'product':product})

# def admin_borrow(request):
#     borrow = Borrow.objects.all()
#     return render(request, 'Borrow.html', {'borrow':borrow})


def accept_borrow(request, id):

    borrow = Borrow.objects.filter(id=id).first()

    borrow.status = 'ACCEPTED'
    borrow.save()

    return redirect('admin_borrow')

def reject_borrow(request, id):
    
    borrow = Borrow.objects.filter(id=id).first()

    borrow.status = 'REJECTED'
    borrow.save()

    return redirect('admin_borrow')

# def admin_dashboard(request):
#     print("ADMIN DASHBOARD EXECUTED")

#     total_users = User.objects.count()

#     return render(request, 'admin.html', {
#         'total_users': total_users,
#     })

from Payment.models import GroupPayment

def owner_payments(request):

    payments = GroupPayment.objects.filter(
        borrows__product__user=request.user
    ).distinct()

    return render(
        request,
        'owner_payments.html',
        {
            'payments': payments
        }
    )
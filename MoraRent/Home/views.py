from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import *
from Categories.models import *
from django.db.models import Q
from Product.models import *
from Testimonial.models import Testimonial


# Create your views here.


def index(request):
    slide = Slider.objects.all()
    categorie = Cat.objects.all()
    # featured_products = Product.objects.all()[:4]
    product = Product.objects.filter(
    validation_status='approved').order_by(
    '-is_featured',
    '-id')[:5]
    
    testimonials = Testimonial.objects.filter(
    status='approved').order_by(
    '-created_at')[:6]
    
    
    for item in product:

        is_rented = item.borrow_set.filter(
            status='ACCEPTED'
        ).exists()

        item.statut_calcule = (
            'loué'
            if is_rented
            else 'disponible'
        )

        if request.user.is_authenticated:

            item.is_borrowed_by_me = item.borrow_set.filter(
                borrower=request.user,
                status='ACCEPTED'
            ).exists()

        else:

            item.is_borrowed_by_me = False
    
    # product = Product.objects.all()

    return render(request,'home.html', {'slide':slide, 
                                        'categorie':categorie, 
                                        # 'featured_products':featured_products,
                                        'product': product,
                                        'testimonials': testimonials,
                                        })
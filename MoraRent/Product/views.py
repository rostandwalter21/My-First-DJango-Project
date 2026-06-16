from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import *
from .ProductForm import *
from django.contrib import messages
from django.db.models import Q
from django.core.paginator import Paginator
from django.contrib.auth.decorators import login_required
from Accounts.models import *
from django.db.models import Q
from Borrow.models import *
from Borrow.models import *
from Subscription.models import Subscription

# Create your views here.

# ----------vue produit------------
def product_view(request):
    query = request.GET.get('recherche','')
    product = Product.objects.filter(validation_status='approved').order_by('-is_featured','-id')
    if query:
        product = product.filter(Q(title__icontains=query))
    for item in product:
        is_rented = item.borrow_set.filter(status='ACCEPTED').exists()
        item.statut_calcule = (
            'loué'
            if is_rented
            else 'disponible')
        if request.user.is_authenticated:
            item.is_borrowed_by_me = item.borrow_set.filter(
                borrower=request.user,status='ACCEPTED').exists()
        else:
            item.is_borrowed_by_me = False
            
    form = ProductForm()
    
    # pagination
    paginator = Paginator(product, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request,'product_view.html',{'product': page_obj,'query': query, 'form':form,'page_obj':page_obj})
    
# ---------------------ajout produit--------------------    
@login_required
def add_product(request):
    if request.method == "POST":
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid() :
            product = form.save(commit=False)
            product.user = request.user
            product.validation_status = 'pending'
            subscription = Subscription.objects.filter(user=request.user).first()
            if not subscription:
                subscription = Subscription.objects.create(user=request.user,plan='free',active=True) 
            products_count = Product.objects.filter(user=request.user, validation_status='approved').count()
            if ( subscription.plan == 'free' and products_count >= 3):
                messages.error(request,"Le plan gratuit est limité à 3 produits. Passez Premium pour publier davantage d'objets.")
                return redirect('product_view')
            
            product.save()
            messages.success(request, "Product add successfuly")
            return redirect('product_view')
        else:
            print(form.errors)
    else :
        form = ProductForm()
    return render(request, 'Product_view.html', {'form':form})

# --------------------detail produit----------------------
def read_product(request,id):
    product = Product.objects.filter(id=id,validation_status='approved').first()
    
    if not product :
        return render(request, '404.html', status=404)
    return render(request, 'detail.html', {'product':product})

# --------------------modification produit-------------------------
def product_update(request,id):
    product = Product.objects.filter(id=id).first()
    if request.method == "POST":
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            product = form.save(commit=False)
            product.validation_status = 'pending'
            product.save()
            messages.success(request, "successfuly update")
            return redirect('product_view')
    else :
        form = ProductForm(instance=product)
    return render(request, 'modif_form.html', {'form':form, 'product':product})

# --------------------suppression produit--------------
def product_delete(request,id):
    product = Product.objects.filter(id=id).first()
    product.delete()
    return redirect('product_view')

# -----------------admin product view-----------------
@login_required
def admin_products(request):
    if not request.user.is_superuser:
        return redirect('home')
    products = Product.objects.filter(validation_status='pending')
    return render(request,'admin_products.html',{'products': products})

# ------------------produit approbation-------------------
@login_required
def approve_product(request,product_id):
    if not request.user.is_superuser:
        return redirect('home')
    product = Product.objects.filter(id=product_id).first()

    if product:
        product.validation_status = 'approved'
        product.save()
    return redirect('admin_products')

# --------------refus produit----------------    
@login_required
def reject_product(request,product_id):
    if not request.user.is_superuser:
        return redirect('home')
    product = Product.objects.filter(id=product_id).first()
    if not product:
        return redirect('admin_products')
    
    if request.method == "POST":
        product.validation_status = ('rejected')
        product.admin_comment = (request.POST.get('comment'))
        product.save()
        return redirect('admin_products')

    return render(
        request,
        'reject_product.html',{'product': product})
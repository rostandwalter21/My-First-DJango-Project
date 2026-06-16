from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from .models import *
from .borrowForms import *
from datetime import date
from django.contrib.auth.decorators import login_required

# Create your views here.
def Borrow_view(request):
    return HttpResponse('Borrow')


@login_required
def create_borrow(request, product_id):

    product = Product.objects.filter(
        id=product_id
    ).first()

    if not product:
        return redirect('product_view')

    # Empêcher de louer son propre produit
    if product.user == request.user:
        return redirect('product_view')

    # Vérifier si le produit est déjà loué
    already_borrowed = Borrow.objects.filter(
        product=product,
        status='ACCEPTED'
    ).exists()

    if already_borrowed:
        return redirect('product_view')

    if request.method == "POST":

        form = BorrowForm(request.POST)

        if form.is_valid():

            borrow = form.save(commit=False)

            borrow.borrower = request.user
            borrow.product = product

            days = (
                borrow.end_date -
                borrow.start_date
            ).days

            # Caution définie par le propriétaire
            borrow.caution_price = (
                product.caution_price
            )

            # Prix location + caution
            borrow.total_price = (
                (days * product.price_per_day)
                + product.caution_price
            )

            borrow.save()

            return redirect(
                'payment',
                borrow.id
            )

    else:

        form = BorrowForm()

    return render(
        request,
        'create.html',
        {
            'form': form,
            'product': product,
            'today': date.today().isoformat(),
        }
    )

@login_required
def return_product(request, product_id):
    
    borrow = Borrow.objects.filter(
        product_id=product_id,
        borrower=request.user,
        status='ACCEPTED'
    ).first()
    
    if borrow:
        borrow.status = 'RETURNED'
        borrow.save()

        borrow.product.statut = 'disponible'
        borrow.product.save()
        
    return redirect('product_view')

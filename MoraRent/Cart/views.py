from django.shortcuts import *
from django.contrib.auth.decorators import login_required

from .models import *
from Product.models import *
from .Cartforms import *
from datetime import datetime

from Borrow.models import Borrow
from Payment.models import Payment

@login_required
def add_to_cart(request, product_id):

    product = get_object_or_404(
        Product,
        id=product_id
    )

    cart, created = Cart.objects.get_or_create(
        user=request.user
    )

    already_exists = CartItem.objects.filter(
        cart=cart,
        product=product
    ).exists()

    if not already_exists:

        CartItem.objects.create(
            cart=cart,
            product=product
        )

    return redirect('product_view')

@login_required
def cart_view(request):

    cart, created = Cart.objects.get_or_create(
        user=request.user
    )

    items = CartItem.objects.filter(
        cart=cart
    )

    total = 0

    for item in items:

        total += item.product.price_per_day

    return render(
        request,
        'cart.html',
        {
            'items': items,
            'total': total
        }
    )
    
@login_required
def remove_cart_item(request,id):

    item = get_object_or_404(
        CartItem,
        id=id
    )

    if item.cart.user == request.user:

        item.delete()

    return redirect('cart')


from datetime import datetime
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

@login_required
def borrow_cart(request):

    cart = Cart.objects.filter(
        user=request.user
    ).first()

    items = CartItem.objects.filter(
        cart=cart
    )

    if not items.exists():
        return redirect('cart')

    total_per_day = 0
    total_caution = 0

    for item in items:

        total_per_day += (
            item.product.price_per_day
        )

        total_caution += (
            item.product.caution_price
        )

    if request.method == "POST":

        # ==========================
        # CONFIRMATION LOCATION
        # ==========================

        if "confirm_borrow" in request.POST:

            start_date = datetime.strptime(
                request.POST.get("start_date"),
                "%Y-%m-%d"
            ).date()

            end_date = datetime.strptime(
                request.POST.get("end_date"),
                "%Y-%m-%d"
            ).date()

            days = (
                end_date -
                start_date
            ).days

            created_borrows = []

            total_price = 0

            for item in items:

                borrow_total = (
                    item.product.price_per_day * days
                ) + item.product.caution_price

                borrow = Borrow.objects.create(

                    borrower=request.user,

                    product=item.product,

                    start_date=start_date,

                    end_date=end_date,

                    caution_price=item.product.caution_price,

                    total_price=borrow_total,

                    status='PENDING'
                )

                created_borrows.append(
                    borrow.id
                )

                total_price += borrow_total

            request.session[
                'created_borrows'
            ] = created_borrows

            request.session[
                'cart_total_price'
            ] = float(total_price)

            items.delete()

            return redirect(
                'group_payment'
            )

        # ==========================
        # CALCUL DU PRIX
        # ==========================

        form = BorrowCartForm(
            request.POST
        )

        if form.is_valid():

            start_date = form.cleaned_data[
                'start_date'
            ]

            end_date = form.cleaned_data[
                'end_date'
            ]

            days = (
                end_date -
                start_date
            ).days

            total_price = (
                total_per_day * days
            ) + total_caution

            return render(
                request,
                'borrow_cart.html',
                {
                    'items': items,
                    'form': form,
                    'days': days,
                    'total_per_day': total_per_day,
                    'total_caution': total_caution,
                    'total_price': total_price,
                }
            )

    else:

        form = BorrowCartForm()

    return render(
        request,
        'borrow_cart.html',
        {
            'items': items,
            'form': form,
            'total_per_day': total_per_day,
            'total_caution': total_caution,
        }
    )
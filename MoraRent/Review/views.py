from django.shortcuts import *
from django.contrib.auth.decorators import login_required

from Borrow.models import Borrow

from .models import Review
from .forms import ReviewForm


@login_required
def add_review(request, borrow_id):

    borrow = get_object_or_404(
        Borrow,
        id=borrow_id,
        borrower=request.user,
        status='RETURNED'
    )

    already_reviewed = Review.objects.filter(
        borrow=borrow
    ).exists()

    if already_reviewed:

        return redirect('profil')

    if request.method == "POST":

        form = ReviewForm(
            request.POST
        )

        if form.is_valid():

            review = form.save(
                commit=False
            )

            review.borrow = borrow

            review.reviewer = request.user

            review.save()

            return redirect(
                'profil'
            )

    else:

        form = ReviewForm()

    return render(
        request,
        'review_form.html',
        {
            'form': form,
            'borrow': borrow
        }
    )
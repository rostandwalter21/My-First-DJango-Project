from django.shortcuts import *
from .models import *
from .forms import *
from django.contrib import messages
from django.http import HttpResponse

from django.contrib.auth.decorators import login_required


@login_required
def add_testimonial(request):

    already_exists = Testimonial.objects.filter(
        user=request.user
    ).exists()

    if already_exists:

        messages.warning(
            request,
            "Vous avez déjà envoyé un témoignage."
        )

        return redirect('home')

    if request.method == "POST":

        form = TestimonialForm(
            request.POST
        )

        if form.is_valid():

            testimonial = form.save(
                commit=False
            )

            testimonial.user = request.user

            testimonial.status = 'pending'

            testimonial.save()

            messages.success(
                request,
                "Votre témoignage a été envoyé et attend la validation de l'administrateur."
            )

            return redirect('home')

    else:

        form = TestimonialForm()
        
    # return HttpResponse("Testimonial OK")

    return render(
        request,
        'testimonial_form.html',
        {
            'form': form
        }
    )
    
@login_required
def admin_testimonials(request):

    if not request.user.is_superuser:
        return redirect('home')

    testimonials = Testimonial.objects.filter(
        status='pending'
    )

    return render(
        request,
        'admin_testimonials.html',
        {
            'testimonials': testimonials
        }
    )
    
@login_required
def approve_testimonial(
    request,
    testimonial_id
):

    testimonial = Testimonial.objects.filter(
        id=testimonial_id
    ).first()

    testimonial.status = 'approved'

    testimonial.save()

    return redirect(
        'admin_testimonials'
    )
    
@login_required
def reject_testimonial(
    request,
    testimonial_id
):

    testimonial = Testimonial.objects.filter(
        id=testimonial_id
    ).first()

    testimonial.status = 'rejected'

    testimonial.save()

    return redirect(
        'admin_testimonials'
    )
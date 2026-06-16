from django.shortcuts import *
from .forms import *
from .models import *

from django.contrib import messages
from django.contrib.auth.decorators import login_required

from django.shortcuts import *
from django.contrib import messages

from .models import ContactMessage


def contact_view(request):
    
    print("METHOD =", request.method)

    if request.method == "POST":

        ContactMessage.objects.create(

            name=request.POST.get(
                'name'
            ),

            email=request.POST.get(
                'email'
            ),

            subject=request.POST.get(
                'subject'
            ),

            message=request.POST.get(
                'message'
            )
        )

        messages.success(

            request,

            "Votre message a été envoyé avec succès."
        )

        return redirect(
            'contact'
        )

    return render(
        request,
        'home.html'
    )
    
@login_required
def admin_messages(request):

    if not request.user.is_superuser:

        return redirect('home')

    messages_list = ContactMessage.objects.all().order_by(
        '-created_at'
    )

    return render(
        request,
        'admin_messages.html',
        {
            'messages_list': messages_list
        }
    )
    
@login_required
def mark_message_read(request, id):

    if not request.user.is_superuser:
        return redirect('home')

    message = ContactMessage.objects.filter(
        id=id
    ).first()

    if message:

        message.is_read = True

        message.save()

    return redirect(
        'admin_messages'
    )
    
@login_required
def delete_message(request, id):

    if not request.user.is_superuser:
        return redirect('home')

    message = ContactMessage.objects.filter(
        id=id
    ).first()

    if message:

        message.delete()

    return redirect(
        'admin_messages'
    )
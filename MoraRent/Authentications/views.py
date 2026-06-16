from django.shortcuts import render, redirect

from django.contrib.auth import login as login_user, logout as logout_user,authenticate

from django.contrib import messages


from django.http import HttpResponse
from .forms import RegisterForm
from django.contrib.auth.models import User
from Accounts.models import Profil

# Create your views here.

def login_view(request):

    if request.user.is_authenticated:
        return redirect("home")

    error = None

    if request.method == "POST":

        email = request.POST.get('email').strip()

        password = request.POST.get('password')

        user_by_email = User.objects.filter(
            email=email
        ).first()

        user = None

        if user_by_email:

            user = authenticate(
                request,
                username=user_by_email.username,
                password=password
            )

        if user is not None:

            login_user(request, user)

            profile = Profil.objects.filter(
                user=user
            ).first()

            if not profile:

                profile = Profil.objects.create(
                    user=user
                )

            messages.success(
                request,
                "Connexion réussie"
            )

            if profile.role == "admin":
                return redirect("admin")

            return redirect("home")

        else:

            error = "Email ou mot de passe incorrect"

    return render(
        request,
        'login.html',
        {
            'error': error
        }
    )

def register_view(request):
    if request.user.is_authenticated:
        return redirect("home")
    
    form = RegisterForm()
    
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.email = user.email.strip().lower()
            user.username = user.username.strip()
            user.set_password(form.cleaned_data['password1'])
            user.save()
            
            profile = Profil.objects.create(user=user)
            
            login_user(request, user)
            #récuperation de rôle
            if profile.role == "admin":
                return redirect('admin')
            else:
                return redirect('home')
    
    return render(request, 'register.html', {'form': form})

def logout_view(request):
    logout_user(request)
    messages.info(request, "Déconnecté avec succes")
    return redirect('login')
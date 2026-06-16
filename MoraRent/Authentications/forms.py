from django import forms 
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from django.contrib.auth.password_validation import validate_password
from validations.name import validate_human_name
from validations.email import validate_email
import re

class RegisterForm(forms.ModelForm):
    #On ajoute 2 champ NON présents dans User
    password1 = forms.CharField(
        min_length=8,
        max_length=30,
        widget=forms.PasswordInput(attrs={
            'placeholder': 'Mot de passe',
            'class' : 'form-input'
        })
    )
    
    password2 = forms.CharField(
        min_length=8,
        max_length=30,
        widget=forms.PasswordInput(attrs={
            'placeholder': 'Confirmer le mot de passe',
            'class' : 'form-input'
        })
    )
    
    
    # 👤 Champs utilisateur (redéfinis avec widgets)
    first_name = forms.CharField(
        min_length=4,
        max_length=30,
        validators=[validate_human_name],
        widget=forms.TextInput(attrs={
            'placeholder' : 'Prenom',
            'class' : 'form-input'
        })
    )
    
    last_name = forms.CharField(
        min_length=4,
        max_length=30,
        validators=[validate_human_name],
        widget=forms.TextInput(attrs={
            'placeholder' : 'Nom',
            'class' : 'form-input'
        })
    )
    
    # le champ doit contenir au moins 4 caractères
    username = forms.CharField(
        min_length=4,
        max_length=30,
        validators=[validate_human_name],
        widget=forms.TextInput(attrs={
            'placeholder': "Nom d'utilisateur",
            'class': 'form-input'
        })
    )

    email = forms.CharField(  # ← plus EmailField
        min_length=4,
        max_length=40,
        validators=[validate_email],
        widget=forms.EmailInput(attrs={
        'placeholder': 'Adresse email',
        'class': 'form-input'
        })
    )

    
    class Meta :
        model = User
        fields = ['first_name','last_name','username','email']
        
        
    # 🔹 Validation globale
    def clean(self):
        cleaned_data = super().clean()
        password1 = cleaned_data.get("password1")
        password2 = cleaned_data.get("password2")

        if password1 and password2:
            if password1 != password2:
                raise ValidationError("Les mots de passe ne correspondent pas")

            try:
                validate_password(password1)
            except ValidationError as e:
                self.add_error("password1", e)

        return cleaned_data

    def clean_username(self):
        username = self.cleaned_data.get('username').strip()
        if not re.match(r'^[a-zA-Z0-9_]+$',username):
            raise forms.ValidationError("Utilisez uniquement des lettres, chiffres et _")
        if User.objects.filter(username=username).exists():raise forms.ValidationError("Ce nom d'utilisateur existe déjà.")
        return username

    def clean_email(self):
        email = self.cleaned_data.get('email').strip().lower()
        pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
        if not re.match(pattern,email):
            raise forms.ValidationError("Veuillez entrer une adresse email valide.")
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError("Cette adresse email est déjà utilisée.")
        return email
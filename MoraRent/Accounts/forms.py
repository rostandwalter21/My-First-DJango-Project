from django import forms
from .models import *

class ProfilForm(forms.ModelForm):
    class Meta :
        model = Profil
        exclude = ['user','role','bio']
        fields = '__all__'
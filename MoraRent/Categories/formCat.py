from django import forms
from .models import *

class CatForm(forms.ModelForm):
    class Meta :
        model = Cat
        fields = ['title','description','icon']
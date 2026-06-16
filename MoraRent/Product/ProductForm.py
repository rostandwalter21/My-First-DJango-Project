from django import forms
from .models import *

class ProductForm(forms.ModelForm):
    class Meta :
        model = Product
        exclude = ['user']
        fields = [
    'image',
    'title',
    'description',
    'price_per_day',
    'caution_price',
    'categorie',
]
    def clean_caution_price(self):
        caution = self.cleaned_data.get('caution_price')
        if caution < 0:
            raise forms.ValidationError("La caution ne peut pas être négative.")
        return caution
        
    
        

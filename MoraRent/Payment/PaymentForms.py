from django import forms
from .models import Payment
from django import forms
from .models import GroupPayment

class PaymentForm(forms.ModelForm):
    class Meta:
        model = Payment
        fields = [
            'payment_method',
            'payment_reference',
            'payment_capture',
            'cin_front_image',
            'cin_selfie_image',
            'description',
        ]
    

class GroupPaymentForm(forms.ModelForm):

    class Meta:

        model = GroupPayment

        fields = [

            'payment_method',

            'payment_reference',

            'payment_capture',

            'cin_front_image',

            'cin_back_image',

        ]
from django import forms
from .models import SubscriptionPayment


class SubscriptionPaymentForm(forms.ModelForm):

    class Meta:

        model = SubscriptionPayment

        fields = [

            'payment_reference',

            'payment_capture'

        ]
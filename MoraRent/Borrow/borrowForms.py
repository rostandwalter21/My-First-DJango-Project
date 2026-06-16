from django import forms
from .models import Borrow
from datetime import date

class BorrowForm(forms.ModelForm):

    class Meta:
        model = Borrow
        fields = [
            'start_date',
            'end_date',
        ]

        widgets = {
            'start_date': forms.DateInput(
                attrs={
                    'type': 'date',
                    'min': date.today().isoformat()
                }
            ),

            'end_date': forms.DateInput(
                attrs={
                    'type': 'date'
                }
            ),
        }

    def clean(self):

        cleaned_data = super().clean()

        start_date = cleaned_data.get('start_date')
        end_date = cleaned_data.get('end_date')

        if not start_date or not end_date:
            return cleaned_data

        if start_date < date.today():
            raise forms.ValidationError(
                "La date de début ne peut pas être dans le passé."
            )

        if end_date <= start_date:
            raise forms.ValidationError(
                "La date de fin doit être après la date de début."
            )

        days = (end_date - start_date).days

        if days > 30:
            raise forms.ValidationError(
                "La durée maximale de location est de 30 jours."
            )

        return cleaned_data
from django import forms
from .models import Payment
from reservations.models import Reservation


class PaymentForm(forms.ModelForm):
    class Meta:
        model = Payment
        fields = ['payment_date', 'payment_method', 'amount', 'currency', 'exchange_rate', 'note', 'payment_proof']
        widgets = {
            'payment_date': forms.DateInput(attrs={'type': 'date'}),
        }


class PaymentStandaloneForm(forms.ModelForm):
    class Meta:
        model = Payment
        fields = ['payment_date', 'payment_method', 'amount', 'currency', 'exchange_rate', 'note', 'payment_proof']
        widgets = {
            'payment_date': forms.DateInput(attrs={'type': 'date'}),
            'reservation': forms.HiddenInput(),
        }

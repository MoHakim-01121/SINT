from django import forms
from .models import Client

class ClientForm(forms.ModelForm):
    class Meta:
        model = Client
        fields = ['name', 'owner', 'owner_contact', 'pic', 'pic_contact', 'address']
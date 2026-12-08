import re
from django import forms
from .models import Client


class ClientForm(forms.ModelForm):
    telephone = forms.CharField(
        max_length=20,
        widget=forms.TextInput(attrs={
            'type': 'tel',
            'inputmode': 'numeric',
            'placeholder': '034 12 345 67',
        }),
    )

    email = forms.EmailField(
        required=False,
        widget=forms.EmailInput(attrs={'placeholder': 'Email (facultatif)'}),
    )

    class Meta:
        model = Client
        fields = ['nom', 'prenom', 'telephone', 'email', 'adresse']

    # ... gardez ici votre méthode clean_telephone

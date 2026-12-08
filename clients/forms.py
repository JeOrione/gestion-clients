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

    class Meta:
        model = Client
        fields = ['nom', 'prenom', 'telephone', 'email', 'adresse']

    def clean_telephone(self):
        telephone = self.cleaned_data['telephone'].strip()

        # Seuls les chiffres, espaces et un + au début sont autorisés
        if not re.fullmatch(r'\+?[0-9\s]+', telephone):
            raise forms.ValidationError("Le numéro doit contenir uniquement des chiffres.")

        # Compter uniquement les chiffres
        chiffres = re.sub(r'\D', '', telephone)
        if len(chiffres) < 7:
            raise forms.ValidationError("Le numéro doit contenir au moins 7 chiffres.")
        if len(chiffres) > 11:
            raise forms.ValidationError("Le numéro doit contenir au maximum 11 chiffres.")

        return telephone

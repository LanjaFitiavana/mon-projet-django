from django import forms
from .models import Employeur

class FormEmployeur(forms.ModelForm):
    class Meta:
        model =Employeur
        fields = ('nom','prenom','numero','im','date','email')
        widgets = {
           'nom': forms.TextInput(attrs={
               'class':'in',
               'placeholder':'nom',
           }),
           'prenom':forms.TextInput(attrs={
               'class':'in',
               'placeholder':'prenom'
           }),
           'numero':forms.NumberInput(attrs={
               'class':'in',
               'placeholder':'numero'
           }),
           'im': forms.NumberInput(attrs={
               'class':'in',
               'placeholder':'im'
           }),
           'date':forms.DateInput(attrs={
               'class':'in',
               'placeholder':'date de prise de contact'
           }),
           'email':forms.EmailInput(attrs={
               'class':'in',
               'placeholder':'adresse email'
           })
        }

        

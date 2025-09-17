
from django import forms

from .models import *


class catForm(forms.ModelForm):
        class Meta:
            model=category
            fields=['name']
            widgets={
                'name': forms.TextInput(attrs={'class': 'form-control'}),
            }

class BookForm(forms.ModelForm):
    class Meta:
        model=book
        fields=['title','author','photo_book','photo_author','price','rented_price_day','rented_period','total_rented_price','active',
                'status','category'
                ]
        widgets={
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'author':forms.TextInput(attrs={'class':'form-control'}),
            'photo_book':forms.FileInput(attrs={'class':'form-control'}),
            'photo_author':forms.FileInput(attrs={'class':'form-control'}),
            'price':forms.NumberInput(attrs={'class':'form-control'}),
            'rented_price_day':forms.NumberInput(attrs={'class':'form-control','id':'rented_price_day'}),
            'rented_period':forms.NumberInput(attrs={'class':'form-control','id':'rented_period'}),
            'total_rented_price':forms.NumberInput(attrs={'class':'form-control','id':'total_rented_price'}),        
            'active':forms.CheckboxInput(attrs={'class':'form-control'}),
            'status':forms.Select(attrs={'class':'form-control'}),
            'category':forms.Select(attrs={'class':'form-control'})
        }
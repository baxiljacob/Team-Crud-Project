
from django import forms
from .models import Product


class ProductForm(forms.ModelForm):

    class Meta:
        model = Product

        fields = [
            'product_name',
            'category',
            'price',
            'quantity'
        ]

        widgets = {
            'product_name': forms.TextInput(
                attrs={'class': 'form-control'}
            ),
            'category': forms.TextInput(
                attrs={'class': 'form-control'}
            ),
            'price': forms.NumberInput(
                attrs={'class': 'form-control'}
            ),
            'quantity': forms.NumberInput(
                attrs={'class': 'form-control'}
            ),
        }

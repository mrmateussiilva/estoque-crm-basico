"""
Forms para gerenciamento de produtos.
"""
from django import forms
from .models import Product, Category


class ProductForm(forms.ModelForm):
    """Form para criar e editar produtos."""
    
    class Meta:
        model = Product
        fields = ['sku', 'name', 'description', 'category', 'supplier', 'cost_price', 
                  'sale_price', 'weight', 'width', 'height', 'length', 'photo', 'barcode', 'is_active']
        widgets = {
            'sku': forms.TextInput(attrs={'class': 'form-control', 'required': True}),
            'name': forms.TextInput(attrs={'class': 'form-control', 'required': True}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'category': forms.Select(attrs={'class': 'form-control'}),
            'supplier': forms.Select(attrs={'class': 'form-control'}),
            'cost_price': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'required': True}),
            'sale_price': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'required': True}),
            'weight': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.001'}),
            'width': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'height': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'length': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'barcode': forms.TextInput(attrs={'class': 'form-control'}),
            'is_active': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }


class CategoryForm(forms.ModelForm):
    """Form para criar e editar categorias."""
    
    class Meta:
        model = Category
        fields = ['name', 'description', 'is_active']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'required': True}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'is_active': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }



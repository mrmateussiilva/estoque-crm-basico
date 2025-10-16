"""
Forms para gerenciamento de vendas.
"""
from django import forms
from .models import Order, OrderItem


class OrderForm(forms.ModelForm):
    """Form para criar e editar pedidos."""
    
    class Meta:
        model = Order
        fields = ['customer', 'discount', 'notes']
        widgets = {
            'customer': forms.Select(attrs={'class': 'form-control', 'required': True}),
            'discount': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'value': '0'}),
            'notes': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }


class OrderItemForm(forms.ModelForm):
    """Form para adicionar itens ao pedido."""
    
    class Meta:
        model = OrderItem
        fields = ['product', 'quantity', 'unit_price']
        widgets = {
            'product': forms.Select(attrs={'class': 'form-control', 'required': True}),
            'quantity': forms.NumberInput(attrs={'class': 'form-control', 'min': '1', 'required': True}),
            'unit_price': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'required': True}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Definir preço de venda do produto como padrão
        self.fields['unit_price'].widget.attrs['readonly'] = False



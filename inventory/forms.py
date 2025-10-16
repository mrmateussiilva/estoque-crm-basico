"""
Forms para gerenciamento de estoque.
"""
from django import forms
from .models import Inventory, StockMovement


class InventoryForm(forms.ModelForm):
    """Form para editar estoque."""
    
    class Meta:
        model = Inventory
        fields = ['product', 'quantity', 'location']
        widgets = {
            'product': forms.Select(attrs={'class': 'form-control'}),
            'quantity': forms.NumberInput(attrs={'class': 'form-control', 'min': '0'}),
            'location': forms.TextInput(attrs={'class': 'form-control'}),
        }


class StockAdjustmentForm(forms.Form):
    """Form para ajuste manual de estoque."""
    
    ADJUSTMENT_CHOICES = [
        ('IN', 'Entrada'),
        ('OUT', 'Saída'),
        ('ADJUSTMENT', 'Ajuste'),
        ('RETURN', 'Devolução'),
    ]
    
    quantity = forms.IntegerField(
        label='Quantidade',
        widget=forms.NumberInput(attrs={'class': 'form-control'}),
        help_text='Use valores positivos para adicionar e negativos para remover'
    )
    type = forms.ChoiceField(
        label='Tipo de Movimentação',
        choices=ADJUSTMENT_CHOICES,
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    reference = forms.CharField(
        label='Referência',
        required=False,
        widget=forms.TextInput(attrs={'class': 'form-control'}),
        help_text='Ex: Nota Fiscal, Pedido de Compra, etc.'
    )
    notes = forms.CharField(
        label='Observações',
        required=False,
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 3})
    )



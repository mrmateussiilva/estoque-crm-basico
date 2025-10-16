"""
Models para controle de estoque e movimentações.
"""
from django.db import models
from django.conf import settings
from django.core.validators import MinValueValidator


class Inventory(models.Model):
    """Modelo para controle de estoque atual de produtos."""
    
    product = models.OneToOneField(
        'products.Product',
        on_delete=models.CASCADE,
        related_name='inventory',
        verbose_name='Produto'
    )
    quantity = models.IntegerField('Quantidade', default=0, validators=[MinValueValidator(0)])
    location = models.CharField('Localização', max_length=100, blank=True, help_text='Ex: Corredor A, Prateleira 3')
    last_updated = models.DateTimeField('Última Atualização', auto_now=True)
    
    class Meta:
        verbose_name = 'Estoque'
        verbose_name_plural = 'Estoques'
        ordering = ['product__name']
    
    def __str__(self):
        return f"{self.product.name} - Qtd: {self.quantity}"
    
    def is_low_stock(self):
        """Verifica se o estoque está baixo."""
        return self.quantity < settings.LOW_STOCK_THRESHOLD
    
    def adjust_stock(self, quantity, movement_type, reference='', user=None):
        """
        Ajusta o estoque e cria um registro de movimentação.
        quantity: quantidade a adicionar (positivo) ou remover (negativo)
        """
        old_quantity = self.quantity
        self.quantity += quantity
        
        if self.quantity < 0:
            raise ValueError('Estoque não pode ser negativo')
        
        self.save()
        
        # Criar movimento
        StockMovement.objects.create(
            product=self.product,
            quantity=quantity,
            type=movement_type,
            reference=reference,
            old_quantity=old_quantity,
            new_quantity=self.quantity,
            created_by=user
        )
        
        return self


class StockMovement(models.Model):
    """Modelo para registrar todas as movimentações de estoque."""
    
    TYPE_CHOICES = [
        ('IN', 'Entrada'),
        ('OUT', 'Saída'),
        ('ADJUSTMENT', 'Ajuste'),
        ('RETURN', 'Devolução'),
        ('TRANSFER', 'Transferência'),
    ]
    
    product = models.ForeignKey(
        'products.Product',
        on_delete=models.CASCADE,
        related_name='movements',
        verbose_name='Produto'
    )
    quantity = models.IntegerField('Quantidade')  # Pode ser positivo ou negativo
    type = models.CharField('Tipo', max_length=20, choices=TYPE_CHOICES)
    reference = models.CharField('Referência', max_length=200, blank=True, help_text='Ex: Pedido #123, Nota Fiscal 456')
    old_quantity = models.IntegerField('Quantidade Anterior')
    new_quantity = models.IntegerField('Quantidade Nova')
    notes = models.TextField('Observações', blank=True)
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='stock_movements',
        verbose_name='Criado por'
    )
    created_at = models.DateTimeField('Criado em', auto_now_add=True)
    
    class Meta:
        verbose_name = 'Movimentação de Estoque'
        verbose_name_plural = 'Movimentações de Estoque'
        ordering = ['-created_at']
    
    def __str__(self):
        sign = '+' if self.quantity >= 0 else ''
        return f"{self.product.sku} - {self.get_type_display()}: {sign}{self.quantity}"


class StockAlert(models.Model):
    """Modelo para alertas de estoque baixo."""
    
    product = models.ForeignKey(
        'products.Product',
        on_delete=models.CASCADE,
        related_name='stock_alerts',
        verbose_name='Produto'
    )
    threshold = models.IntegerField('Limite Mínimo', validators=[MinValueValidator(0)])
    is_resolved = models.BooleanField('Resolvido', default=False)
    resolved_at = models.DateTimeField('Resolvido em', null=True, blank=True)
    resolved_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='resolved_alerts',
        verbose_name='Resolvido por'
    )
    created_at = models.DateTimeField('Criado em', auto_now_add=True)
    
    class Meta:
        verbose_name = 'Alerta de Estoque'
        verbose_name_plural = 'Alertas de Estoque'
        ordering = ['-created_at']
    
    def __str__(self):
        status = 'Resolvido' if self.is_resolved else 'Pendente'
        return f"{self.product.name} - {status}"



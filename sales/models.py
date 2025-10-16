"""
Models para gerenciamento de vendas e pedidos.
"""
from django.db import models
from django.conf import settings
from django.core.validators import MinValueValidator
from decimal import Decimal


class Order(models.Model):
    """Modelo para pedidos de venda."""
    
    STATUS_CHOICES = [
        ('DRAFT', 'Rascunho'),
        ('CONFIRMED', 'Confirmado'),
        ('SHIPPED', 'Enviado'),
        ('DELIVERED', 'Entregue'),
        ('CANCELLED', 'Cancelado'),
    ]
    
    order_number = models.CharField('Número do Pedido', max_length=50, unique=True)
    customer = models.ForeignKey(
        'customers.Customer',
        on_delete=models.PROTECT,
        related_name='orders',
        verbose_name='Cliente'
    )
    seller = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name='sales',
        verbose_name='Vendedor'
    )
    status = models.CharField('Status', max_length=20, choices=STATUS_CHOICES, default='DRAFT')
    total = models.DecimalField('Total', max_digits=10, decimal_places=2, default=0)
    discount = models.DecimalField(
        'Desconto',
        max_digits=10,
        decimal_places=2,
        default=0,
        validators=[MinValueValidator(Decimal('0'))]
    )
    notes = models.TextField('Observações', blank=True)
    created_at = models.DateTimeField('Criado em', auto_now_add=True)
    updated_at = models.DateTimeField('Atualizado em', auto_now=True)
    confirmed_at = models.DateTimeField('Confirmado em', null=True, blank=True)
    shipped_at = models.DateTimeField('Enviado em', null=True, blank=True)
    delivered_at = models.DateTimeField('Entregue em', null=True, blank=True)
    
    class Meta:
        verbose_name = 'Pedido'
        verbose_name_plural = 'Pedidos'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Pedido {self.order_number} - {self.customer.name}"
    
    def calculate_total(self):
        """Calcula o total do pedido baseado nos itens."""
        items_total = sum(item.subtotal for item in self.items.all())
        self.total = items_total - self.discount
        self.save()
        return self.total
    
    def confirm_order(self, user=None):
        """Confirma o pedido e reduz o estoque."""
        from django.utils import timezone
        
        if self.status != 'DRAFT':
            raise ValueError('Apenas pedidos em rascunho podem ser confirmados')
        
        # Verificar estoque disponível
        for item in self.items.all():
            inventory = item.product.inventory
            if inventory.quantity < item.quantity:
                raise ValueError(f'Estoque insuficiente para {item.product.name}')
        
        # Reduzir estoque
        for item in self.items.all():
            inventory = item.product.inventory
            inventory.adjust_stock(
                quantity=-item.quantity,
                movement_type='OUT',
                reference=f'Pedido {self.order_number}',
                user=user
            )
        
        self.status = 'CONFIRMED'
        self.confirmed_at = timezone.now()
        self.save()
    
    def cancel_order(self, user=None):
        """Cancela o pedido e devolve o estoque se já foi confirmado."""
        from django.utils import timezone
        
        if self.status == 'CANCELLED':
            raise ValueError('Pedido já está cancelado')
        
        # Se foi confirmado, devolver estoque
        if self.status in ['CONFIRMED', 'SHIPPED']:
            for item in self.items.all():
                inventory = item.product.inventory
                inventory.adjust_stock(
                    quantity=item.quantity,
                    movement_type='RETURN',
                    reference=f'Cancelamento Pedido {self.order_number}',
                    user=user
                )
        
        self.status = 'CANCELLED'
        self.save()


class OrderItem(models.Model):
    """Modelo para itens de pedido."""
    
    order = models.ForeignKey(
        Order,
        on_delete=models.CASCADE,
        related_name='items',
        verbose_name='Pedido'
    )
    product = models.ForeignKey(
        'products.Product',
        on_delete=models.PROTECT,
        related_name='order_items',
        verbose_name='Produto'
    )
    quantity = models.IntegerField('Quantidade', validators=[MinValueValidator(1)])
    unit_price = models.DecimalField(
        'Preço Unitário',
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(Decimal('0.01'))]
    )
    subtotal = models.DecimalField('Subtotal', max_digits=10, decimal_places=2, default=0)
    
    class Meta:
        verbose_name = 'Item do Pedido'
        verbose_name_plural = 'Itens do Pedido'
        ordering = ['id']
    
    def __str__(self):
        return f"{self.product.name} x{self.quantity}"
    
    def save(self, *args, **kwargs):
        """Calcula o subtotal antes de salvar."""
        self.subtotal = self.quantity * self.unit_price
        super().save(*args, **kwargs)
        # Atualizar total do pedido
        self.order.calculate_total()



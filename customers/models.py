"""
Models para gerenciamento de clientes.
"""
from django.db import models
from django.core.validators import EmailValidator


class Customer(models.Model):
    """Modelo para clientes."""
    
    name = models.CharField('Nome', max_length=200)
    email = models.EmailField('Email', validators=[EmailValidator()], blank=True)
    phone = models.CharField('Telefone', max_length=20, blank=True)
    mobile = models.CharField('Celular', max_length=20, blank=True)
    address = models.TextField('Endereço', blank=True)
    city = models.CharField('Cidade', max_length=100, blank=True)
    state = models.CharField('Estado', max_length=2, blank=True)
    zip_code = models.CharField('CEP', max_length=10, blank=True)
    document = models.CharField('CPF/CNPJ', max_length=20, unique=True, blank=True, null=True)
    notes = models.TextField('Observações', blank=True)
    is_active = models.BooleanField('Ativo', default=True)
    created_at = models.DateTimeField('Criado em', auto_now_add=True)
    updated_at = models.DateTimeField('Atualizado em', auto_now=True)
    
    class Meta:
        verbose_name = 'Cliente'
        verbose_name_plural = 'Clientes'
        ordering = ['name']
    
    def __str__(self):
        return self.name
    
    def get_full_address(self):
        """Retorna o endereço completo formatado."""
        parts = [self.address, self.city, self.state, self.zip_code]
        return ', '.join([p for p in parts if p])
    
    def total_orders(self):
        """Retorna o total de pedidos do cliente."""
        return self.orders.count()
    
    def total_spent(self):
        """Retorna o total gasto pelo cliente."""
        from sales.models import Order
        return self.orders.filter(
            status__in=['CONFIRMED', 'SHIPPED']
        ).aggregate(total=models.Sum('total'))['total'] or 0



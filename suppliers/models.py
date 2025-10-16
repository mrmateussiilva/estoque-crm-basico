"""
Models para gerenciamento de fornecedores.
"""
from django.db import models


class Supplier(models.Model):
    """Modelo para fornecedores."""
    
    name = models.CharField('Nome', max_length=200)
    contact_name = models.CharField('Nome do Contato', max_length=100, blank=True)
    email = models.EmailField('Email', blank=True)
    phone = models.CharField('Telefone', max_length=20, blank=True)
    address = models.TextField('Endereço', blank=True)
    city = models.CharField('Cidade', max_length=100, blank=True)
    state = models.CharField('Estado', max_length=2, blank=True)
    zip_code = models.CharField('CEP', max_length=10, blank=True)
    document = models.CharField('CNPJ', max_length=20, unique=True, blank=True, null=True)
    notes = models.TextField('Observações', blank=True)
    is_active = models.BooleanField('Ativo', default=True)
    created_at = models.DateTimeField('Criado em', auto_now_add=True)
    updated_at = models.DateTimeField('Atualizado em', auto_now=True)
    
    class Meta:
        verbose_name = 'Fornecedor'
        verbose_name_plural = 'Fornecedores'
        ordering = ['name']
    
    def __str__(self):
        return self.name
    
    def products_count(self):
        """Retorna o número de produtos fornecidos."""
        return self.products.count()



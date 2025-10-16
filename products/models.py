"""
Models para gerenciamento de produtos e categorias.
"""
from django.db import models
from django.core.validators import MinValueValidator
from decimal import Decimal


class Category(models.Model):
    """Modelo para categorias de produtos."""
    
    name = models.CharField('Nome', max_length=100, unique=True)
    description = models.TextField('Descrição', blank=True)
    is_active = models.BooleanField('Ativo', default=True)
    created_at = models.DateTimeField('Criado em', auto_now_add=True)
    
    class Meta:
        verbose_name = 'Categoria'
        verbose_name_plural = 'Categorias'
        ordering = ['name']
    
    def __str__(self):
        return self.name


class Product(models.Model):
    """Modelo para produtos."""
    
    sku = models.CharField('SKU', max_length=50, unique=True)
    name = models.CharField('Nome', max_length=200)
    description = models.TextField('Descrição', blank=True)
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='products',
        verbose_name='Categoria'
    )
    supplier = models.ForeignKey(
        'suppliers.Supplier',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='products',
        verbose_name='Fornecedor'
    )
    cost_price = models.DecimalField(
        'Preço de Custo',
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(Decimal('0.01'))]
    )
    sale_price = models.DecimalField(
        'Preço de Venda',
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(Decimal('0.01'))]
    )
    weight = models.DecimalField(
        'Peso (kg)',
        max_digits=8,
        decimal_places=3,
        blank=True,
        null=True
    )
    width = models.DecimalField(
        'Largura (cm)',
        max_digits=8,
        decimal_places=2,
        blank=True,
        null=True
    )
    height = models.DecimalField(
        'Altura (cm)',
        max_digits=8,
        decimal_places=2,
        blank=True,
        null=True
    )
    length = models.DecimalField(
        'Comprimento (cm)',
        max_digits=8,
        decimal_places=2,
        blank=True,
        null=True
    )
    photo = models.ImageField('Foto', upload_to='products/', blank=True, null=True)
    barcode = models.CharField('Código de Barras', max_length=50, blank=True)
    is_active = models.BooleanField('Ativo', default=True)
    created_at = models.DateTimeField('Criado em', auto_now_add=True)
    updated_at = models.DateTimeField('Atualizado em', auto_now=True)
    
    class Meta:
        verbose_name = 'Produto'
        verbose_name_plural = 'Produtos'
        ordering = ['name']
    
    def __str__(self):
        return f"{self.sku} - {self.name}"
    
    def profit_margin(self):
        """Calcula a margem de lucro percentual."""
        if self.cost_price > 0:
            return ((self.sale_price - self.cost_price) / self.cost_price) * 100
        return 0
    
    def profit_amount(self):
        """Calcula o lucro unitário."""
        return self.sale_price - self.cost_price
    
    def current_stock(self):
        """Retorna o estoque atual do produto."""
        try:
            return self.inventory.quantity
        except:
            return 0
    
    def is_low_stock(self):
        """Verifica se o estoque está baixo."""
        from django.conf import settings
        return self.current_stock() < settings.LOW_STOCK_THRESHOLD



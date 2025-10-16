"""
Testes para o app products.
"""
from django.test import TestCase
from decimal import Decimal
from products.models import Product, Category
from suppliers.models import Supplier


class ProductModelTests(TestCase):
    """Testes para o modelo Product."""
    
    def setUp(self):
        """Setup para testes."""
        self.category = Category.objects.create(name='Eletrônicos')
        self.supplier = Supplier.objects.create(name='Fornecedor Teste')
        self.product = Product.objects.create(
            sku='TEST-001',
            name='Produto Teste',
            category=self.category,
            supplier=self.supplier,
            cost_price=Decimal('100.00'),
            sale_price=Decimal('150.00')
        )
    
    def test_product_creation(self):
        """Testa criação de produto."""
        self.assertEqual(self.product.sku, 'TEST-001')
        self.assertEqual(self.product.name, 'Produto Teste')
    
    def test_product_profit_margin(self):
        """Testa cálculo de margem de lucro."""
        margin = self.product.profit_margin()
        self.assertEqual(margin, 50.0)  # (150-100)/100 * 100 = 50%
    
    def test_product_profit_amount(self):
        """Testa cálculo de lucro unitário."""
        profit = self.product.profit_amount()
        self.assertEqual(profit, Decimal('50.00'))
    
    def test_product_string_representation(self):
        """Testa representação string do produto."""
        expected = 'TEST-001 - Produto Teste'
        self.assertEqual(str(self.product), expected)



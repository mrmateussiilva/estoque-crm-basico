"""
Testes para o app sales.
"""
from django.test import TestCase
from decimal import Decimal
from django.contrib.auth import get_user_model

from customers.models import Customer
from products.models import Product, Category
from inventory.models import Inventory
from sales.models import Order, OrderItem

User = get_user_model()


class OrderModelTests(TestCase):
    """Testes para o modelo Order."""
    
    def setUp(self):
        """Setup para testes."""
        self.customer = Customer.objects.create(
            name='Cliente Teste',
            email='cliente@test.com'
        )
        self.seller = User.objects.create_user(
            username='seller_test',
            password='test123',
            role='seller'
        )
        self.category = Category.objects.create(name='Teste')
        self.product = Product.objects.create(
            sku='ORDER-001',
            name='Produto Pedido',
            category=self.category,
            cost_price=Decimal('50.00'),
            sale_price=Decimal('100.00')
        )
        self.inventory = Inventory.objects.create(
            product=self.product,
            quantity=100
        )
        self.order = Order.objects.create(
            order_number='ORD-TEST-001',
            customer=self.customer,
            seller=self.seller,
            status='DRAFT'
        )
    
    def test_order_creation(self):
        """Testa criação de pedido."""
        self.assertEqual(self.order.order_number, 'ORD-TEST-001')
        self.assertEqual(self.order.status, 'DRAFT')
    
    def test_order_calculate_total(self):
        """Testa cálculo de total do pedido."""
        OrderItem.objects.create(
            order=self.order,
            product=self.product,
            quantity=2,
            unit_price=Decimal('100.00')
        )
        OrderItem.objects.create(
            order=self.order,
            product=self.product,
            quantity=3,
            unit_price=Decimal('100.00')
        )
        
        total = self.order.calculate_total()
        self.assertEqual(total, Decimal('500.00'))  # 2*100 + 3*100
    
    def test_order_confirm_reduces_stock(self):
        """Testa que confirmar pedido reduz estoque."""
        OrderItem.objects.create(
            order=self.order,
            product=self.product,
            quantity=10,
            unit_price=Decimal('100.00')
        )
        
        initial_stock = self.inventory.quantity
        self.order.confirm_order(user=self.seller)
        
        self.inventory.refresh_from_db()
        self.assertEqual(self.inventory.quantity, initial_stock - 10)
        self.assertEqual(self.order.status, 'CONFIRMED')
    
    def test_order_confirm_insufficient_stock_error(self):
        """Testa erro ao confirmar pedido sem estoque suficiente."""
        OrderItem.objects.create(
            order=self.order,
            product=self.product,
            quantity=200,  # Mais que o estoque disponível
            unit_price=Decimal('100.00')
        )
        
        with self.assertRaises(ValueError):
            self.order.confirm_order(user=self.seller)
    
    def test_order_cancel_returns_stock(self):
        """Testa que cancelar pedido confirmado devolve estoque."""
        OrderItem.objects.create(
            order=self.order,
            product=self.product,
            quantity=10,
            unit_price=Decimal('100.00')
        )
        
        self.order.confirm_order(user=self.seller)
        initial_stock = self.inventory.quantity
        
        self.order.cancel_order(user=self.seller)
        
        self.inventory.refresh_from_db()
        self.assertEqual(self.inventory.quantity, initial_stock + 10)
        self.assertEqual(self.order.status, 'CANCELLED')



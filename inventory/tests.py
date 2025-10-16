"""
Testes para o app inventory.
"""
from django.test import TestCase
from decimal import Decimal
from django.contrib.auth import get_user_model

from products.models import Product, Category
from inventory.models import Inventory, StockMovement

User = get_user_model()


class InventoryModelTests(TestCase):
    """Testes para o modelo Inventory."""
    
    def setUp(self):
        """Setup para testes."""
        self.category = Category.objects.create(name='Teste')
        self.product = Product.objects.create(
            sku='INV-001',
            name='Produto Inventário',
            category=self.category,
            cost_price=Decimal('50.00'),
            sale_price=Decimal('100.00')
        )
        self.inventory = Inventory.objects.create(
            product=self.product,
            quantity=50
        )
        self.user = User.objects.create_user(
            username='test_user',
            password='test123'
        )
    
    def test_inventory_creation(self):
        """Testa criação de estoque."""
        self.assertEqual(self.inventory.quantity, 50)
        self.assertEqual(self.inventory.product, self.product)
    
    def test_stock_adjustment_add(self):
        """Testa adição de estoque."""
        self.inventory.adjust_stock(
            quantity=10,
            movement_type='IN',
            reference='Test add',
            user=self.user
        )
        self.assertEqual(self.inventory.quantity, 60)
        
        # Verificar se movimento foi criado
        movement = StockMovement.objects.filter(product=self.product).first()
        self.assertIsNotNone(movement)
        self.assertEqual(movement.quantity, 10)
        self.assertEqual(movement.type, 'IN')
    
    def test_stock_adjustment_remove(self):
        """Testa remoção de estoque."""
        self.inventory.adjust_stock(
            quantity=-20,
            movement_type='OUT',
            reference='Test remove',
            user=self.user
        )
        self.assertEqual(self.inventory.quantity, 30)
    
    def test_stock_adjustment_negative_error(self):
        """Testa que não é possível ter estoque negativo."""
        with self.assertRaises(ValueError):
            self.inventory.adjust_stock(
                quantity=-100,
                movement_type='OUT',
                reference='Test error',
                user=self.user
            )



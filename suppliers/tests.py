"""
Testes para o app suppliers.
"""
from django.test import TestCase
from suppliers.models import Supplier


class SupplierModelTests(TestCase):
    """Testes para o modelo Supplier."""
    
    def test_supplier_creation(self):
        """Testa criação de fornecedor."""
        supplier = Supplier.objects.create(
            name='Fornecedor ABC',
            contact_name='Maria Santos',
            email='contato@abc.com',
            phone='1133334444'
        )
        
        self.assertEqual(supplier.name, 'Fornecedor ABC')
        self.assertEqual(supplier.contact_name, 'Maria Santos')
    
    def test_supplier_string_representation(self):
        """Testa representação string do fornecedor."""
        supplier = Supplier.objects.create(name='XYZ Ltda')
        self.assertEqual(str(supplier), 'XYZ Ltda')



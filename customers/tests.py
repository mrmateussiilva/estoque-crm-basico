"""
Testes para o app customers.
"""
from django.test import TestCase
from customers.models import Customer


class CustomerModelTests(TestCase):
    """Testes para o modelo Customer."""
    
    def setUp(self):
        """Setup para testes."""
        self.customer = Customer.objects.create(
            name='João Silva',
            email='joao@test.com',
            phone='11999999999',
            address='Rua Teste, 123',
            city='São Paulo',
            state='SP',
            zip_code='01234-567'
        )
    
    def test_customer_creation(self):
        """Testa criação de cliente."""
        self.assertEqual(self.customer.name, 'João Silva')
        self.assertEqual(self.customer.email, 'joao@test.com')
    
    def test_customer_full_address(self):
        """Testa método get_full_address."""
        address = self.customer.get_full_address()
        self.assertIn('Rua Teste, 123', address)
        self.assertIn('São Paulo', address)
        self.assertIn('SP', address)
    
    def test_customer_string_representation(self):
        """Testa representação string do cliente."""
        self.assertEqual(str(self.customer), 'João Silva')



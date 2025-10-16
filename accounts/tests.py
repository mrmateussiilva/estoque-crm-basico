"""
Testes para o app accounts.
"""
from django.test import TestCase
from django.contrib.auth import get_user_model

User = get_user_model()


class UserModelTests(TestCase):
    """Testes para o modelo User."""
    
    def setUp(self):
        """Setup para testes."""
        self.admin_user = User.objects.create_user(
            username='admin_test',
            password='test123',
            role='admin',
            is_superuser=True
        )
        self.seller_user = User.objects.create_user(
            username='seller_test',
            password='test123',
            role='seller'
        )
        self.warehouse_user = User.objects.create_user(
            username='warehouse_test',
            password='test123',
            role='warehouse'
        )
    
    def test_user_creation(self):
        """Testa criação de usuário."""
        self.assertEqual(self.seller_user.username, 'seller_test')
        self.assertEqual(self.seller_user.role, 'seller')
    
    def test_user_is_admin(self):
        """Testa verificação de admin."""
        self.assertTrue(self.admin_user.is_admin())
        self.assertFalse(self.seller_user.is_admin())
    
    def test_user_can_manage_inventory(self):
        """Testa permissão de gerenciar estoque."""
        self.assertTrue(self.warehouse_user.can_manage_inventory())
        self.assertFalse(self.seller_user.can_manage_inventory())
    
    def test_user_string_representation(self):
        """Testa representação string do usuário."""
        self.seller_user.first_name = 'John'
        self.seller_user.last_name = 'Doe'
        self.seller_user.save()
        self.assertIn('John Doe', str(self.seller_user))



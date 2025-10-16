"""
Models para autenticação e usuários com roles customizados.
"""
from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """
    Modelo customizado de usuário com campos extras e roles.
    Roles: admin (superuser), manager, seller, warehouse
    """
    ROLE_CHOICES = [
        ('admin', 'Administrador'),
        ('manager', 'Gerente'),
        ('seller', 'Vendedor'),
        ('warehouse', 'Estoquista'),
    ]
    
    phone = models.CharField('Telefone', max_length=20, blank=True)
    company = models.CharField('Empresa', max_length=100, blank=True)
    role = models.CharField('Perfil', max_length=20, choices=ROLE_CHOICES, default='seller')
    photo = models.ImageField('Foto', upload_to='users/', blank=True, null=True)
    created_at = models.DateTimeField('Criado em', auto_now_add=True)
    updated_at = models.DateTimeField('Atualizado em', auto_now=True)
    
    class Meta:
        verbose_name = 'Usuário'
        verbose_name_plural = 'Usuários'
        ordering = ['-date_joined']
    
    def __str__(self):
        return f"{self.get_full_name() or self.username} ({self.get_role_display()})"
    
    def is_admin(self):
        """Verifica se o usuário é admin."""
        return self.is_superuser or self.role == 'admin'
    
    def is_manager(self):
        """Verifica se o usuário é gerente."""
        return self.role == 'manager' or self.is_admin()
    
    def is_seller(self):
        """Verifica se o usuário é vendedor."""
        return self.role == 'seller' or self.is_manager()
    
    def is_warehouse(self):
        """Verifica se o usuário é estoquista."""
        return self.role == 'warehouse' or self.is_manager()
    
    def can_manage_inventory(self):
        """Verifica se pode gerenciar estoque."""
        return self.role in ['warehouse', 'manager', 'admin'] or self.is_superuser
    
    def can_approve_orders(self):
        """Verifica se pode aprovar pedidos."""
        return self.role in ['manager', 'admin'] or self.is_superuser



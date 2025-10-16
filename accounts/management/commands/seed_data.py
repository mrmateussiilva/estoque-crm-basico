"""
Management command para popular o banco de dados com dados de exemplo.
"""
from django.core.management.base import BaseCommand
from django.db import transaction
from faker import Faker
import random
from decimal import Decimal

from accounts.models import User
from customers.models import Customer
from suppliers.models import Supplier
from products.models import Product, Category
from inventory.models import Inventory
from sales.models import Order, OrderItem

fake = Faker('pt_BR')


class Command(BaseCommand):
    help = 'Popula o banco de dados com dados de exemplo'

    def handle(self, *args, **kwargs):
        self.stdout.write('Iniciando população do banco de dados...')
        
        with transaction.atomic():
            # Limpar dados existentes (opcional)
            self.stdout.write('Limpando dados existentes...')
            
            # Criar usuários por role
            self.stdout.write('Criando usuários...')
            self.create_users()
            
            # Criar categorias
            self.stdout.write('Criando categorias...')
            categories = self.create_categories()
            
            # Criar fornecedores
            self.stdout.write('Criando fornecedores...')
            suppliers = self.create_suppliers()
            
            # Criar produtos
            self.stdout.write('Criando produtos...')
            products = self.create_products(categories, suppliers)
            
            # Criar estoque inicial
            self.stdout.write('Criando estoque inicial...')
            self.create_inventory(products)
            
            # Criar clientes
            self.stdout.write('Criando clientes...')
            customers = self.create_customers()
            
            # Criar pedidos
            self.stdout.write('Criando pedidos...')
            self.create_orders(customers, products)
        
        self.stdout.write(self.style.SUCCESS('✅ Dados criados com sucesso!'))
        self.stdout.write('\n' + '='*50)
        self.stdout.write('CREDENCIAIS DE ACESSO:')
        self.stdout.write('='*50)
        self.stdout.write('Admin: admin / admin123')
        self.stdout.write('Gerente: manager / manager123')
        self.stdout.write('Vendedor: seller / seller123')
        self.stdout.write('Estoquista: warehouse / warehouse123')
        self.stdout.write('='*50)

    def create_users(self):
        """Cria 2 usuários por role."""
        users_data = [
            ('admin', 'Administrador do Sistema', 'admin', 'admin123', True),
            ('admin', 'Admin Secundário', 'admin2', 'admin123', False),
            ('manager', 'Gerente Principal', 'manager', 'manager123', False),
            ('manager', 'Gerente Comercial', 'manager2', 'manager123', False),
            ('seller', 'Vendedor João', 'seller', 'seller123', False),
            ('seller', 'Vendedora Maria', 'seller2', 'seller123', False),
            ('warehouse', 'Estoquista Carlos', 'warehouse', 'warehouse123', False),
            ('warehouse', 'Estoquista Ana', 'warehouse2', 'warehouse123', False),
        ]
        
        for role, full_name, username, password, is_superuser in users_data:
            first_name, last_name = full_name.rsplit(' ', 1) if ' ' in full_name else (full_name, '')
            user = User.objects.create_user(
                username=username,
                password=password,
                email=f'{username}@crm.com',
                first_name=first_name,
                last_name=last_name,
                role=role,
                phone=fake.phone_number(),
                company='CRM Django Corp',
                is_superuser=is_superuser,
                is_staff=True
            )
            self.stdout.write(f'  ✓ Usuário criado: {username} ({role})')

    def create_categories(self):
        """Cria categorias de produtos."""
        categories_names = [
            'Eletrônicos', 'Móveis', 'Roupas', 'Alimentos', 
            'Ferramentas', 'Livros', 'Esportes', 'Decoração'
        ]
        categories = []
        for name in categories_names:
            category = Category.objects.create(
                name=name,
                description=fake.text(max_nb_chars=100),
                is_active=True
            )
            categories.append(category)
        return categories

    def create_suppliers(self):
        """Cria fornecedores."""
        suppliers = []
        for i in range(5):
            supplier = Supplier.objects.create(
                name=fake.company(),
                contact_name=fake.name(),
                email=fake.company_email(),
                phone=fake.phone_number(),
                address=fake.street_address(),
                city=fake.city(),
                state=fake.estado_sigla(),
                zip_code=fake.postcode(),
                document=fake.cnpj(),
                is_active=True
            )
            suppliers.append(supplier)
        return suppliers

    def create_products(self, categories, suppliers):
        """Cria produtos."""
        products = []
        product_names = [
            'Notebook Dell', 'Mouse Logitech', 'Teclado Mecânico', 'Monitor Samsung',
            'Cadeira Gamer', 'Mesa de Escritório', 'Webcam HD', 'Headset Gamer',
            'SSD 500GB', 'Memória RAM 16GB', 'Impressora HP', 'Cabo HDMI',
            'Hub USB', 'Mousepad Gamer', 'Suporte para Monitor', 'Luminária LED',
            'Organizador de Mesa', 'Caixa de Som', 'Microfone USB', 'Adaptador USB-C'
        ]
        
        for i, name in enumerate(product_names):
            cost_price = Decimal(random.randint(50, 500))
            sale_price = cost_price * Decimal(random.uniform(1.3, 2.5))
            
            product = Product.objects.create(
                sku=f'PRD-{1000+i}',
                name=name,
                description=fake.text(max_nb_chars=200),
                category=random.choice(categories),
                supplier=random.choice(suppliers),
                cost_price=cost_price,
                sale_price=sale_price.quantize(Decimal('0.01')),
                weight=Decimal(random.uniform(0.1, 5.0)).quantize(Decimal('0.001')),
                barcode=fake.ean13(),
                is_active=True
            )
            products.append(product)
        return products

    def create_inventory(self, products):
        """Cria estoque inicial para produtos."""
        for product in products:
            quantity = random.randint(0, 100)
            Inventory.objects.create(
                product=product,
                quantity=quantity,
                location=f'Corredor {random.choice("ABCD")}, Prateleira {random.randint(1, 10)}'
            )

    def create_customers(self):
        """Cria clientes."""
        customers = []
        for i in range(10):
            customer = Customer.objects.create(
                name=fake.name(),
                email=fake.email(),
                phone=fake.phone_number(),
                mobile=fake.phone_number(),
                address=fake.street_address(),
                city=fake.city(),
                state=fake.estado_sigla(),
                zip_code=fake.postcode(),
                document=fake.cpf() if random.random() > 0.3 else fake.cnpj(),
                notes=fake.text(max_nb_chars=100) if random.random() > 0.5 else '',
                is_active=True
            )
            customers.append(customer)
        return customers

    def create_orders(self, customers, products):
        """Cria pedidos de exemplo."""
        sellers = User.objects.filter(role__in=['seller', 'manager'])
        statuses = ['DRAFT', 'CONFIRMED', 'SHIPPED', 'DELIVERED', 'CANCELLED']
        
        for i in range(5):
            order = Order.objects.create(
                order_number=f'ORD-{2000+i}',
                customer=random.choice(customers),
                seller=random.choice(sellers),
                status=random.choice(statuses),
                discount=Decimal(random.randint(0, 50)),
                notes=fake.text(max_nb_chars=100) if random.random() > 0.5 else ''
            )
            
            # Adicionar itens ao pedido
            num_items = random.randint(1, 5)
            for _ in range(num_items):
                product = random.choice(products)
                quantity = random.randint(1, 5)
                OrderItem.objects.create(
                    order=order,
                    product=product,
                    quantity=quantity,
                    unit_price=product.sale_price
                )
            
            order.calculate_total()



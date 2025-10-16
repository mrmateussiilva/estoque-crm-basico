"""
Testes para o app invoices.
"""
from django.test import TestCase
from decimal import Decimal
from django.contrib.auth import get_user_model
from django.utils import timezone

from customers.models import Customer
from products.models import Product, Category
from sales.models import Order, OrderItem
from invoices.models import Invoice, Payment

User = get_user_model()


class InvoiceModelTests(TestCase):
    """Testes para o modelo Invoice."""
    
    def setUp(self):
        """Setup para testes."""
        self.customer = Customer.objects.create(name='Cliente Invoice')
        self.seller = User.objects.create_user(username='seller', password='test123')
        self.order = Order.objects.create(
            order_number='ORD-INV-001',
            customer=self.customer,
            seller=self.seller,
            status='CONFIRMED',
            total=Decimal('500.00')
        )
        self.invoice = Invoice.objects.create(
            invoice_number='INV-001',
            order=self.order,
            status='PENDING',
            created_by=self.seller
        )
    
    def test_invoice_total_amount(self):
        """Testa que o total da fatura é igual ao total do pedido."""
        self.assertEqual(self.invoice.total_amount(), Decimal('500.00'))
    
    def test_invoice_paid_amount(self):
        """Testa cálculo de valor pago."""
        Payment.objects.create(
            invoice=self.invoice,
            method='CASH',
            amount=Decimal('200.00'),
            payment_date=timezone.now().date()
        )
        self.assertEqual(self.invoice.paid_amount(), Decimal('200.00'))
    
    def test_invoice_remaining_amount(self):
        """Testa cálculo de valor restante."""
        Payment.objects.create(
            invoice=self.invoice,
            method='CASH',
            amount=Decimal('200.00'),
            payment_date=timezone.now().date()
        )
        self.assertEqual(self.invoice.remaining_amount(), Decimal('300.00'))
    
    def test_invoice_mark_as_paid(self):
        """Testa marcação de fatura como paga."""
        Payment.objects.create(
            invoice=self.invoice,
            method='CASH',
            amount=Decimal('500.00'),
            payment_date=timezone.now().date()
        )
        self.invoice.mark_as_paid()
        self.assertEqual(self.invoice.status, 'PAID')
        self.assertIsNotNone(self.invoice.paid_at)



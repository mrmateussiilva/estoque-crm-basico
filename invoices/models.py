"""
Models para gerenciamento de faturas e pagamentos.
"""
from django.db import models
from django.conf import settings
from django.core.validators import MinValueValidator
from decimal import Decimal


class Invoice(models.Model):
    """Modelo para faturas/notas fiscais."""
    
    STATUS_CHOICES = [
        ('PENDING', 'Pendente'),
        ('PAID', 'Pago'),
        ('CANCELLED', 'Cancelada'),
        ('OVERDUE', 'Vencida'),
    ]
    
    invoice_number = models.CharField('Número da Fatura', max_length=50, unique=True)
    order = models.ForeignKey(
        'sales.Order',
        on_delete=models.PROTECT,
        related_name='invoices',
        verbose_name='Pedido'
    )
    status = models.CharField('Status', max_length=20, choices=STATUS_CHOICES, default='PENDING')
    issued_at = models.DateTimeField('Emitida em', auto_now_add=True)
    due_date = models.DateField('Data de Vencimento', null=True, blank=True)
    paid_at = models.DateTimeField('Paga em', null=True, blank=True)
    notes = models.TextField('Observações', blank=True)
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        related_name='created_invoices',
        verbose_name='Criado por'
    )
    
    class Meta:
        verbose_name = 'Fatura'
        verbose_name_plural = 'Faturas'
        ordering = ['-issued_at']
    
    def __str__(self):
        return f"Fatura {self.invoice_number} - {self.order.customer.name}"
    
    def total_amount(self):
        """Retorna o valor total da fatura."""
        return self.order.total
    
    def paid_amount(self):
        """Retorna o valor já pago."""
        return sum(payment.amount for payment in self.payments.all())
    
    def remaining_amount(self):
        """Retorna o valor restante a pagar."""
        return self.total_amount() - self.paid_amount()
    
    def mark_as_paid(self):
        """Marca a fatura como paga."""
        from django.utils import timezone
        if self.remaining_amount() <= 0:
            self.status = 'PAID'
            self.paid_at = timezone.now()
            self.save()


class Payment(models.Model):
    """Modelo para pagamentos de faturas."""
    
    METHOD_CHOICES = [
        ('CASH', 'Dinheiro'),
        ('CREDIT_CARD', 'Cartão de Crédito'),
        ('DEBIT_CARD', 'Cartão de Débito'),
        ('BANK_TRANSFER', 'Transferência Bancária'),
        ('PIX', 'PIX'),
        ('BOLETO', 'Boleto'),
        ('CHECK', 'Cheque'),
        ('OTHER', 'Outro'),
    ]
    
    invoice = models.ForeignKey(
        Invoice,
        on_delete=models.CASCADE,
        related_name='payments',
        verbose_name='Fatura'
    )
    method = models.CharField('Método de Pagamento', max_length=20, choices=METHOD_CHOICES)
    amount = models.DecimalField(
        'Valor',
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(Decimal('0.01'))]
    )
    payment_date = models.DateField('Data do Pagamento')
    reference = models.CharField('Referência', max_length=200, blank=True, help_text='Número da transação, cheque, etc.')
    notes = models.TextField('Observações', blank=True)
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        related_name='payments_created',
        verbose_name='Registrado por'
    )
    created_at = models.DateTimeField('Registrado em', auto_now_add=True)
    
    class Meta:
        verbose_name = 'Pagamento'
        verbose_name_plural = 'Pagamentos'
        ordering = ['-payment_date']
    
    def __str__(self):
        return f"Pagamento {self.get_method_display()} - R$ {self.amount}"
    
    def save(self, *args, **kwargs):
        """Após salvar, verificar se fatura foi quitada."""
        super().save(*args, **kwargs)
        self.invoice.mark_as_paid()



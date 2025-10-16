"""
Admin configuration para invoices app.
"""
from django.contrib import admin
from .models import Invoice, Payment


class PaymentInline(admin.TabularInline):
    """Inline para pagamentos da fatura."""
    model = Payment
    extra = 1
    fields = ['method', 'amount', 'payment_date', 'reference']


@admin.register(Invoice)
class InvoiceAdmin(admin.ModelAdmin):
    """Admin para modelo Invoice."""
    
    list_display = ['invoice_number', 'order', 'status', 'issued_at', 'due_date', 'paid_at']
    list_filter = ['status', 'issued_at', 'due_date']
    search_fields = ['invoice_number', 'order__order_number', 'order__customer__name']
    readonly_fields = ['invoice_number', 'issued_at', 'paid_at']
    inlines = [PaymentInline]


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    """Admin para modelo Payment."""
    
    list_display = ['invoice', 'method', 'amount', 'payment_date', 'created_at']
    list_filter = ['method', 'payment_date', 'created_at']
    search_fields = ['invoice__invoice_number', 'reference']
    readonly_fields = ['created_at']



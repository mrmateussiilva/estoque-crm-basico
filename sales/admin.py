"""
Admin configuration para sales app.
"""
from django.contrib import admin
from .models import Order, OrderItem


class OrderItemInline(admin.TabularInline):
    """Inline para itens do pedido."""
    model = OrderItem
    extra = 1
    fields = ['product', 'quantity', 'unit_price', 'subtotal']
    readonly_fields = ['subtotal']


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    """Admin para modelo Order."""
    
    list_display = ['order_number', 'customer', 'seller', 'status', 'total', 'created_at']
    list_filter = ['status', 'created_at', 'seller']
    search_fields = ['order_number', 'customer__name', 'seller__username']
    readonly_fields = ['order_number', 'total', 'created_at', 'updated_at', 'confirmed_at', 'shipped_at', 'delivered_at']
    inlines = [OrderItemInline]
    
    fieldsets = [
        ('Informações do Pedido', {
            'fields': ('order_number', 'customer', 'seller', 'status')
        }),
        ('Valores', {
            'fields': ('total', 'discount')
        }),
        ('Datas', {
            'fields': ('created_at', 'updated_at', 'confirmed_at', 'shipped_at', 'delivered_at')
        }),
        ('Observações', {
            'fields': ('notes',)
        }),
    ]


@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    """Admin para modelo OrderItem."""
    
    list_display = ['order', 'product', 'quantity', 'unit_price', 'subtotal']
    list_filter = ['order__status']
    search_fields = ['order__order_number', 'product__name', 'product__sku']
    readonly_fields = ['subtotal']



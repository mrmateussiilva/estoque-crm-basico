"""
Admin configuration para inventory app.
"""
from django.contrib import admin
from .models import Inventory, StockMovement, StockAlert


@admin.register(Inventory)
class InventoryAdmin(admin.ModelAdmin):
    """Admin para modelo Inventory."""
    
    list_display = ['product', 'quantity', 'location', 'last_updated']
    list_filter = ['last_updated']
    search_fields = ['product__name', 'product__sku', 'location']
    readonly_fields = ['last_updated']


@admin.register(StockMovement)
class StockMovementAdmin(admin.ModelAdmin):
    """Admin para modelo StockMovement."""
    
    list_display = ['product', 'type', 'quantity', 'old_quantity', 'new_quantity', 'reference', 'created_by', 'created_at']
    list_filter = ['type', 'created_at']
    search_fields = ['product__name', 'product__sku', 'reference']
    readonly_fields = ['created_at']
    
    def has_add_permission(self, request):
        """Não permitir criação manual de movimentações."""
        return False


@admin.register(StockAlert)
class StockAlertAdmin(admin.ModelAdmin):
    """Admin para modelo StockAlert."""
    
    list_display = ['product', 'threshold', 'is_resolved', 'created_at', 'resolved_at']
    list_filter = ['is_resolved', 'created_at']
    search_fields = ['product__name', 'product__sku']
    readonly_fields = ['created_at']



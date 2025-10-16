"""
Admin configuration para suppliers app.
"""
from django.contrib import admin
from .models import Supplier


@admin.register(Supplier)
class SupplierAdmin(admin.ModelAdmin):
    """Admin para modelo Supplier."""
    
    list_display = ['name', 'contact_name', 'email', 'phone', 'city', 'is_active', 'created_at']
    list_filter = ['is_active', 'state', 'created_at']
    search_fields = ['name', 'contact_name', 'email', 'phone', 'document']
    list_editable = ['is_active']
    readonly_fields = ['created_at', 'updated_at']



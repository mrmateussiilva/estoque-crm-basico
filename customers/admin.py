"""
Admin configuration para customers app.
"""
from django.contrib import admin
from .models import Customer


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    """Admin para modelo Customer."""
    
    list_display = ['name', 'email', 'phone', 'city', 'is_active', 'created_at']
    list_filter = ['is_active', 'state', 'created_at']
    search_fields = ['name', 'email', 'phone', 'document', 'city']
    list_editable = ['is_active']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = [
        ('Informações Básicas', {
            'fields': ('name', 'email', 'document', 'is_active')
        }),
        ('Contato', {
            'fields': ('phone', 'mobile')
        }),
        ('Endereço', {
            'fields': ('address', 'city', 'state', 'zip_code')
        }),
        ('Outras Informações', {
            'fields': ('notes', 'created_at', 'updated_at')
        }),
    ]



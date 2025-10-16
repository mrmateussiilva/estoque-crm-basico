"""
Admin configuration para products app.
"""
from django.contrib import admin
from .models import Category, Product


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    """Admin para modelo Category."""
    
    list_display = ['name', 'is_active', 'created_at']
    list_filter = ['is_active', 'created_at']
    search_fields = ['name', 'description']
    list_editable = ['is_active']


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    """Admin para modelo Product."""
    
    list_display = ['sku', 'name', 'category', 'cost_price', 'sale_price', 'is_active', 'created_at']
    list_filter = ['is_active', 'category', 'supplier', 'created_at']
    search_fields = ['sku', 'name', 'barcode', 'description']
    list_editable = ['is_active']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = [
        ('Informações Básicas', {
            'fields': ('sku', 'name', 'description', 'category', 'supplier', 'is_active')
        }),
        ('Preços', {
            'fields': ('cost_price', 'sale_price')
        }),
        ('Dimensões e Peso', {
            'fields': ('weight', 'width', 'height', 'length')
        }),
        ('Outros', {
            'fields': ('photo', 'barcode', 'created_at', 'updated_at')
        }),
    ]



"""
Views para dashboard e relatórios.
"""
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.db.models import Sum, Count, Q
from django.utils import timezone
from datetime import timedelta
from sales.models import Order
from products.models import Product
from customers.models import Customer
from inventory.models import Inventory, StockAlert
from invoices.models import Invoice


@login_required
def dashboard(request):
    """Dashboard principal com KPIs e estatísticas."""
    
    # Período de análise (últimos 30 dias)
    today = timezone.now().date()
    thirty_days_ago = today - timedelta(days=30)
    
    # KPIs de vendas
    total_sales = Order.objects.filter(
        status__in=['CONFIRMED', 'SHIPPED', 'DELIVERED'],
        created_at__date__gte=thirty_days_ago
    ).aggregate(total=Sum('total'))['total'] or 0
    
    total_orders = Order.objects.filter(
        created_at__date__gte=thirty_days_ago
    ).count()
    
    pending_orders = Order.objects.filter(
        status='DRAFT'
    ).count()
    
    # KPIs de estoque
    low_stock_count = Inventory.objects.filter(
        quantity__lt=10
    ).count()
    
    out_of_stock = Inventory.objects.filter(
        quantity=0
    ).count()
    
    # Top 5 produtos mais vendidos
    from sales.models import OrderItem
    top_products = OrderItem.objects.filter(
        order__status__in=['CONFIRMED', 'SHIPPED', 'DELIVERED'],
        order__created_at__date__gte=thirty_days_ago
    ).values('product__name').annotate(
        total_sold=Sum('quantity'),
        revenue=Sum('subtotal')
    ).order_by('-total_sold')[:5]
    
    # Top 5 clientes
    top_customers = Customer.objects.annotate(
        order_count=Count('orders', filter=Q(orders__status__in=['CONFIRMED', 'SHIPPED', 'DELIVERED'])),
        total_spent=Sum('orders__total', filter=Q(orders__status__in=['CONFIRMED', 'SHIPPED', 'DELIVERED']))
    ).order_by('-total_spent')[:5]
    
    # Alertas de estoque
    stock_alerts = StockAlert.objects.filter(
        is_resolved=False
    ).select_related('product')[:10]
    
    # Últimos pedidos
    recent_orders = Order.objects.select_related(
        'customer', 'seller'
    ).order_by('-created_at')[:10]
    
    # Faturas pendentes
    pending_invoices = Invoice.objects.filter(
        status='PENDING'
    ).select_related('order', 'order__customer').count()
    
    context = {
        'total_sales': total_sales,
        'total_orders': total_orders,
        'pending_orders': pending_orders,
        'low_stock_count': low_stock_count,
        'out_of_stock': out_of_stock,
        'top_products': top_products,
        'top_customers': top_customers,
        'stock_alerts': stock_alerts,
        'recent_orders': recent_orders,
        'pending_invoices': pending_invoices,
    }
    
    return render(request, 'reports/dashboard.html', context)


@login_required
def sales_report(request):
    """Relatório de vendas por período."""
    # Implementação básica
    return render(request, 'reports/sales_report.html')


@login_required
def inventory_report(request):
    """Relatório de estoque atual."""
    inventories = Inventory.objects.select_related(
        'product', 'product__category'
    ).order_by('product__name')
    
    return render(request, 'reports/inventory_report.html', {
        'inventories': inventories
    })


@login_required
def low_stock_report(request):
    """Relatório de produtos com estoque baixo."""
    from django.conf import settings
    
    low_stock_items = Inventory.objects.filter(
        quantity__lt=settings.LOW_STOCK_THRESHOLD
    ).select_related('product', 'product__category')
    
    return render(request, 'reports/low_stock_report.html', {
        'low_stock_items': low_stock_items
    })



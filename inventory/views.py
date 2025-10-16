"""
Views para gerenciamento de estoque.
"""
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from .models import Inventory, StockMovement, StockAlert
from .forms import StockAdjustmentForm
from products.models import Product


@login_required
def inventory_list(request):
    """Lista todos os itens do estoque."""
    query = request.GET.get('q', '')
    low_stock = request.GET.get('low_stock', '')
    
    inventories = Inventory.objects.select_related('product', 'product__category').all()
    
    if query:
        inventories = inventories.filter(
            Q(product__sku__icontains=query) |
            Q(product__name__icontains=query)
        )
    
    if low_stock:
        from django.conf import settings
        inventories = inventories.filter(quantity__lt=settings.LOW_STOCK_THRESHOLD)
    
    paginator = Paginator(inventories, 20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    return render(request, 'inventory/inventory_list.html', {
        'page_obj': page_obj,
        'query': query,
        'low_stock_filter': low_stock
    })


@login_required
def inventory_detail(request, pk):
    """Detalhes de um item do estoque."""
    inventory = get_object_or_404(Inventory.objects.select_related('product'), pk=pk)
    movements = inventory.product.movements.all()[:20]
    
    return render(request, 'inventory/inventory_detail.html', {
        'inventory': inventory,
        'movements': movements
    })


@login_required
def stock_adjustment(request, pk):
    """Ajustar estoque de um produto."""
    inventory = get_object_or_404(Inventory, pk=pk)
    
    if not request.user.can_manage_inventory():
        messages.error(request, 'Você não tem permissão para ajustar estoque.')
        return redirect('inventory_detail', pk=pk)
    
    if request.method == 'POST':
        form = StockAdjustmentForm(request.POST)
        if form.is_valid():
            try:
                quantity = form.cleaned_data['quantity']
                movement_type = form.cleaned_data['type']
                reference = form.cleaned_data['reference']
                
                # Ajustar estoque
                inventory.adjust_stock(
                    quantity=quantity,
                    movement_type=movement_type,
                    reference=reference,
                    user=request.user
                )
                
                messages.success(request, f'Estoque de {inventory.product.name} ajustado com sucesso!')
                return redirect('inventory_detail', pk=pk)
            except ValueError as e:
                messages.error(request, str(e))
    else:
        form = StockAdjustmentForm()
    
    return render(request, 'inventory/stock_adjustment.html', {
        'form': form,
        'inventory': inventory
    })


@login_required
def stock_movements(request):
    """Lista todas as movimentações de estoque."""
    movements = StockMovement.objects.select_related('product', 'created_by').all()
    
    paginator = Paginator(movements, 30)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    return render(request, 'inventory/stock_movements.html', {'page_obj': page_obj})


@login_required
def stock_alerts(request):
    """Lista todos os alertas de estoque."""
    show_all = request.GET.get('all', '')
    
    if show_all:
        alerts = StockAlert.objects.select_related('product').all()
    else:
        alerts = StockAlert.objects.select_related('product').filter(is_resolved=False)
    
    return render(request, 'inventory/stock_alerts.html', {
        'alerts': alerts,
        'show_all': show_all
    })



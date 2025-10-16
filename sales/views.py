"""
Views para gerenciamento de vendas.
"""
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from django.utils import timezone
from .models import Order, OrderItem
from .forms import OrderForm, OrderItemForm
import uuid


@login_required
def order_list(request):
    """Lista todos os pedidos."""
    query = request.GET.get('q', '')
    status = request.GET.get('status', '')
    
    orders = Order.objects.select_related('customer', 'seller').all()
    
    if query:
        orders = orders.filter(
            Q(order_number__icontains=query) |
            Q(customer__name__icontains=query)
        )
    
    if status:
        orders = orders.filter(status=status)
    
    paginator = Paginator(orders, 20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    return render(request, 'sales/order_list.html', {
        'page_obj': page_obj,
        'query': query,
        'selected_status': status,
        'status_choices': Order.STATUS_CHOICES
    })


@login_required
def order_detail(request, pk):
    """Detalhes de um pedido."""
    order = get_object_or_404(Order.objects.select_related('customer', 'seller'), pk=pk)
    items = order.items.select_related('product').all()
    
    return render(request, 'sales/order_detail.html', {
        'order': order,
        'items': items
    })


@login_required
def order_create(request):
    """Criar novo pedido."""
    if request.method == 'POST':
        form = OrderForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)
            order.seller = request.user
            order.order_number = f"ORD-{uuid.uuid4().hex[:8].upper()}"
            order.save()
            messages.success(request, f'Pedido {order.order_number} criado com sucesso!')
            return redirect('order_detail', pk=order.pk)
    else:
        form = OrderForm()
    
    return render(request, 'sales/order_form.html', {'form': form, 'action': 'Criar'})


@login_required
def order_update(request, pk):
    """Editar pedido existente."""
    order = get_object_or_404(Order, pk=pk)
    
    if order.status != 'DRAFT':
        messages.error(request, 'Apenas pedidos em rascunho podem ser editados.')
        return redirect('order_detail', pk=pk)
    
    if request.method == 'POST':
        form = OrderForm(request.POST, instance=order)
        if form.is_valid():
            form.save()
            messages.success(request, 'Pedido atualizado com sucesso!')
            return redirect('order_detail', pk=pk)
    else:
        form = OrderForm(instance=order)
    
    return render(request, 'sales/order_form.html', {
        'form': form,
        'order': order,
        'action': 'Editar'
    })


@login_required
def order_add_item(request, pk):
    """Adicionar item ao pedido."""
    order = get_object_or_404(Order, pk=pk)
    
    if order.status != 'DRAFT':
        messages.error(request, 'Não é possível adicionar itens a pedidos confirmados.')
        return redirect('order_detail', pk=pk)
    
    if request.method == 'POST':
        form = OrderItemForm(request.POST)
        if form.is_valid():
            item = form.save(commit=False)
            item.order = order
            item.save()
            messages.success(request, 'Item adicionado ao pedido!')
            return redirect('order_detail', pk=pk)
    else:
        form = OrderItemForm()
    
    return render(request, 'sales/order_item_form.html', {
        'form': form,
        'order': order
    })


@login_required
def order_confirm(request, pk):
    """Confirmar pedido."""
    order = get_object_or_404(Order, pk=pk)
    
    if request.method == 'POST':
        try:
            order.confirm_order(user=request.user)
            messages.success(request, f'Pedido {order.order_number} confirmado com sucesso!')
        except ValueError as e:
            messages.error(request, str(e))
        return redirect('order_detail', pk=pk)
    
    return render(request, 'sales/order_confirm.html', {'order': order})


@login_required
def order_cancel(request, pk):
    """Cancelar pedido."""
    order = get_object_or_404(Order, pk=pk)
    
    if request.method == 'POST':
        try:
            order.cancel_order(user=request.user)
            messages.success(request, f'Pedido {order.order_number} cancelado com sucesso!')
        except ValueError as e:
            messages.error(request, str(e))
        return redirect('order_detail', pk=pk)
    
    return render(request, 'sales/order_cancel.html', {'order': order})



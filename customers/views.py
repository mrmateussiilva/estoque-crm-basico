"""
Views para gerenciamento de clientes.
"""
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from .models import Customer
from .forms import CustomerForm


@login_required
def customer_list(request):
    """Lista todos os clientes com busca e paginação."""
    query = request.GET.get('q', '')
    customers = Customer.objects.all()
    
    if query:
        customers = customers.filter(
            Q(name__icontains=query) |
            Q(email__icontains=query) |
            Q(phone__icontains=query) |
            Q(document__icontains=query)
        )
    
    paginator = Paginator(customers, 20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    return render(request, 'customers/customer_list.html', {
        'page_obj': page_obj,
        'query': query
    })


@login_required
def customer_detail(request, pk):
    """Detalhes de um cliente."""
    customer = get_object_or_404(Customer, pk=pk)
    orders = customer.orders.all()[:10]  # Últimos 10 pedidos
    
    return render(request, 'customers/customer_detail.html', {
        'customer': customer,
        'orders': orders
    })


@login_required
def customer_create(request):
    """Criar novo cliente."""
    if request.method == 'POST':
        form = CustomerForm(request.POST)
        if form.is_valid():
            customer = form.save()
            messages.success(request, f'Cliente {customer.name} criado com sucesso!')
            return redirect('customer_detail', pk=customer.pk)
    else:
        form = CustomerForm()
    
    return render(request, 'customers/customer_form.html', {'form': form, 'action': 'Criar'})


@login_required
def customer_update(request, pk):
    """Editar cliente existente."""
    customer = get_object_or_404(Customer, pk=pk)
    
    if request.method == 'POST':
        form = CustomerForm(request.POST, instance=customer)
        if form.is_valid():
            form.save()
            messages.success(request, f'Cliente {customer.name} atualizado com sucesso!')
            return redirect('customer_detail', pk=customer.pk)
    else:
        form = CustomerForm(instance=customer)
    
    return render(request, 'customers/customer_form.html', {
        'form': form,
        'customer': customer,
        'action': 'Editar'
    })


@login_required
def customer_delete(request, pk):
    """Deletar cliente."""
    customer = get_object_or_404(Customer, pk=pk)
    
    if request.method == 'POST':
        name = customer.name
        customer.delete()
        messages.success(request, f'Cliente {name} removido com sucesso!')
        return redirect('customer_list')
    
    return render(request, 'customers/customer_confirm_delete.html', {'customer': customer})



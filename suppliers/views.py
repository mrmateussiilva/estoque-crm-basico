"""
Views para gerenciamento de fornecedores.
"""
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from .models import Supplier


@login_required
def supplier_list(request):
    """Lista todos os fornecedores."""
    query = request.GET.get('q', '')
    suppliers = Supplier.objects.all()
    
    if query:
        suppliers = suppliers.filter(
            Q(name__icontains=query) |
            Q(contact_name__icontains=query) |
            Q(email__icontains=query)
        )
    
    paginator = Paginator(suppliers, 20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    return render(request, 'suppliers/supplier_list.html', {
        'page_obj': page_obj,
        'query': query
    })


@login_required
def supplier_detail(request, pk):
    """Detalhes de um fornecedor."""
    supplier = get_object_or_404(Supplier, pk=pk)
    products = supplier.products.all()[:20]
    
    return render(request, 'suppliers/supplier_detail.html', {
        'supplier': supplier,
        'products': products
    })



"""
Views para gerenciamento de produtos.
"""
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from .models import Product, Category
from .forms import ProductForm, CategoryForm


@login_required
def product_list(request):
    """Lista todos os produtos com busca e filtros."""
    query = request.GET.get('q', '')
    category_id = request.GET.get('category', '')
    
    products = Product.objects.select_related('category', 'supplier').all()
    
    if query:
        products = products.filter(
            Q(sku__icontains=query) |
            Q(name__icontains=query) |
            Q(barcode__icontains=query)
        )
    
    if category_id:
        products = products.filter(category_id=category_id)
    
    categories = Category.objects.filter(is_active=True)
    
    paginator = Paginator(products, 20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    return render(request, 'products/product_list.html', {
        'page_obj': page_obj,
        'query': query,
        'categories': categories,
        'selected_category': category_id
    })


@login_required
def product_detail(request, pk):
    """Detalhes de um produto."""
    product = get_object_or_404(Product.objects.select_related('category', 'supplier'), pk=pk)
    
    return render(request, 'products/product_detail.html', {'product': product})


@login_required
def product_create(request):
    """Criar novo produto."""
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            product = form.save()
            messages.success(request, f'Produto {product.name} criado com sucesso!')
            return redirect('product_detail', pk=product.pk)
    else:
        form = ProductForm()
    
    return render(request, 'products/product_form.html', {'form': form, 'action': 'Criar'})


@login_required
def product_update(request, pk):
    """Editar produto existente."""
    product = get_object_or_404(Product, pk=pk)
    
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            messages.success(request, f'Produto {product.name} atualizado com sucesso!')
            return redirect('product_detail', pk=product.pk)
    else:
        form = ProductForm(instance=product)
    
    return render(request, 'products/product_form.html', {
        'form': form,
        'product': product,
        'action': 'Editar'
    })


@login_required
def product_delete(request, pk):
    """Deletar produto."""
    product = get_object_or_404(Product, pk=pk)
    
    if request.method == 'POST':
        name = product.name
        product.delete()
        messages.success(request, f'Produto {name} removido com sucesso!')
        return redirect('product_list')
    
    return render(request, 'products/product_confirm_delete.html', {'product': product})



"""
Views para gerenciamento de faturas e pagamentos.
"""
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from .models import Invoice, Payment
import uuid


@login_required
def invoice_list(request):
    """Lista todas as faturas."""
    status = request.GET.get('status', '')
    
    invoices = Invoice.objects.select_related('order', 'order__customer').all()
    
    if status:
        invoices = invoices.filter(status=status)
    
    paginator = Paginator(invoices, 20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    return render(request, 'invoices/invoice_list.html', {
        'page_obj': page_obj,
        'selected_status': status,
        'status_choices': Invoice.STATUS_CHOICES
    })


@login_required
def invoice_detail(request, pk):
    """Detalhes de uma fatura."""
    invoice = get_object_or_404(Invoice.objects.select_related('order', 'order__customer'), pk=pk)
    payments = invoice.payments.all()
    
    return render(request, 'invoices/invoice_detail.html', {
        'invoice': invoice,
        'payments': payments
    })


@login_required
def invoice_create(request, order_pk):
    """Criar fatura para um pedido."""
    from sales.models import Order
    
    order = get_object_or_404(Order, pk=order_pk)
    
    if order.status != 'CONFIRMED':
        messages.error(request, 'Apenas pedidos confirmados podem ter faturas.')
        return redirect('order_detail', pk=order_pk)
    
    # Verificar se já existe fatura para este pedido
    if order.invoices.exists():
        messages.warning(request, 'Este pedido já possui uma fatura.')
        return redirect('invoice_detail', pk=order.invoices.first().pk)
    
    # Criar fatura
    invoice = Invoice.objects.create(
        invoice_number=f"INV-{uuid.uuid4().hex[:8].upper()}",
        order=order,
        created_by=request.user
    )
    
    messages.success(request, f'Fatura {invoice.invoice_number} criada com sucesso!')
    return redirect('invoice_detail', pk=invoice.pk)


@login_required
def invoice_cancel(request, pk):
    """Cancelar fatura."""
    invoice = get_object_or_404(Invoice, pk=pk)
    
    if request.method == 'POST':
        if invoice.payments.exists():
            messages.error(request, 'Não é possível cancelar faturas com pagamentos registrados.')
        else:
            invoice.status = 'CANCELLED'
            invoice.save()
            messages.success(request, 'Fatura cancelada com sucesso!')
        return redirect('invoice_detail', pk=pk)
    
    return render(request, 'invoices/invoice_cancel.html', {'invoice': invoice})



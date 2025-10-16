"""
ViewSets para API REST.
"""
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters

from accounts.models import User
from customers.models import Customer
from suppliers.models import Supplier
from products.models import Product, Category
from inventory.models import Inventory, StockMovement
from sales.models import Order, OrderItem
from invoices.models import Invoice, Payment

from .serializers import (
    UserSerializer, CustomerSerializer, SupplierSerializer,
    ProductSerializer, CategorySerializer, InventorySerializer,
    StockMovementSerializer, OrderSerializer, OrderItemSerializer,
    InvoiceSerializer, PaymentSerializer, OrderCreateSerializer
)


class UserViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet para User (apenas leitura)."""
    
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['username', 'email', 'first_name', 'last_name']
    ordering_fields = ['date_joined', 'username']


class CustomerViewSet(viewsets.ModelViewSet):
    """ViewSet para Customer."""
    
    queryset = Customer.objects.all()
    serializer_class = CustomerSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['is_active', 'state']
    search_fields = ['name', 'email', 'phone', 'document']
    ordering_fields = ['name', 'created_at']


class SupplierViewSet(viewsets.ModelViewSet):
    """ViewSet para Supplier."""
    
    queryset = Supplier.objects.all()
    serializer_class = SupplierSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['is_active']
    search_fields = ['name', 'contact_name', 'email']


class CategoryViewSet(viewsets.ModelViewSet):
    """ViewSet para Category."""
    
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter]
    search_fields = ['name']


class ProductViewSet(viewsets.ModelViewSet):
    """ViewSet para Product."""
    
    queryset = Product.objects.select_related('category', 'supplier').all()
    serializer_class = ProductSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['is_active', 'category', 'supplier']
    search_fields = ['sku', 'name', 'barcode']
    ordering_fields = ['name', 'sale_price', 'created_at']
    
    @action(detail=False, methods=['get'])
    def low_stock(self, request):
        """Retorna produtos com estoque baixo."""
        from django.conf import settings
        products = self.get_queryset().filter(
            inventory__quantity__lt=settings.LOW_STOCK_THRESHOLD
        )
        serializer = self.get_serializer(products, many=True)
        return Response(serializer.data)


class InventoryViewSet(viewsets.ModelViewSet):
    """ViewSet para Inventory."""
    
    queryset = Inventory.objects.select_related('product').all()
    serializer_class = InventorySerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter]
    search_fields = ['product__name', 'product__sku', 'location']
    
    @action(detail=True, methods=['post'])
    def adjust(self, request, pk=None):
        """Ajustar estoque de um produto."""
        inventory = self.get_object()
        quantity = request.data.get('quantity')
        movement_type = request.data.get('type', 'ADJUSTMENT')
        reference = request.data.get('reference', '')
        
        try:
            quantity = int(quantity)
            inventory.adjust_stock(
                quantity=quantity,
                movement_type=movement_type,
                reference=reference,
                user=request.user
            )
            return Response({'message': 'Estoque ajustado com sucesso'})
        except (ValueError, TypeError) as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)


class StockMovementViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet para StockMovement (apenas leitura)."""
    
    queryset = StockMovement.objects.select_related('product', 'created_by').all()
    serializer_class = StockMovementSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['type', 'product']
    ordering_fields = ['created_at']


class OrderViewSet(viewsets.ModelViewSet):
    """ViewSet para Order."""
    
    queryset = Order.objects.select_related('customer', 'seller').prefetch_related('items').all()
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['status', 'customer']
    search_fields = ['order_number', 'customer__name']
    ordering_fields = ['created_at', 'total']
    
    def get_serializer_class(self):
        if self.action == 'create':
            return OrderCreateSerializer
        return OrderSerializer
    
    def perform_create(self, serializer):
        """Adiciona o vendedor ao criar pedido."""
        import uuid
        serializer.save(
            seller=self.request.user,
            order_number=f"ORD-{uuid.uuid4().hex[:8].upper()}"
        )
    
    @action(detail=True, methods=['post'])
    def confirm(self, request, pk=None):
        """Confirmar pedido."""
        order = self.get_object()
        try:
            order.confirm_order(user=request.user)
            return Response({'message': 'Pedido confirmado com sucesso'})
        except ValueError as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=True, methods=['post'])
    def cancel(self, request, pk=None):
        """Cancelar pedido."""
        order = self.get_object()
        try:
            order.cancel_order(user=request.user)
            return Response({'message': 'Pedido cancelado com sucesso'})
        except ValueError as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)


class InvoiceViewSet(viewsets.ModelViewSet):
    """ViewSet para Invoice."""
    
    queryset = Invoice.objects.select_related('order', 'order__customer').prefetch_related('payments').all()
    serializer_class = InvoiceSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['status', 'order']
    search_fields = ['invoice_number', 'order__order_number']
    
    @action(detail=True, methods=['post'])
    def add_payment(self, request, pk=None):
        """Adicionar pagamento à fatura."""
        invoice = self.get_object()
        serializer = PaymentSerializer(data=request.data)
        
        if serializer.is_valid():
            serializer.save(invoice=invoice, created_by=request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class PaymentViewSet(viewsets.ModelViewSet):
    """ViewSet para Payment."""
    
    queryset = Payment.objects.select_related('invoice', 'created_by').all()
    serializer_class = PaymentSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['method', 'invoice']
    ordering_fields = ['payment_date', 'created_at']



"""
Serializers para API REST.
"""
from rest_framework import serializers
from accounts.models import User
from customers.models import Customer
from suppliers.models import Supplier
from products.models import Product, Category
from inventory.models import Inventory, StockMovement
from sales.models import Order, OrderItem
from invoices.models import Invoice, Payment


class UserSerializer(serializers.ModelSerializer):
    """Serializer para User."""
    
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name', 'role', 'phone', 'company', 'date_joined']
        read_only_fields = ['id', 'date_joined']


class CustomerSerializer(serializers.ModelSerializer):
    """Serializer para Customer."""
    
    class Meta:
        model = Customer
        fields = '__all__'


class SupplierSerializer(serializers.ModelSerializer):
    """Serializer para Supplier."""
    
    class Meta:
        model = Supplier
        fields = '__all__'


class CategorySerializer(serializers.ModelSerializer):
    """Serializer para Category."""
    
    class Meta:
        model = Category
        fields = '__all__'


class ProductSerializer(serializers.ModelSerializer):
    """Serializer para Product."""
    
    category_name = serializers.CharField(source='category.name', read_only=True)
    supplier_name = serializers.CharField(source='supplier.name', read_only=True)
    current_stock = serializers.SerializerMethodField()
    
    class Meta:
        model = Product
        fields = '__all__'
    
    def get_current_stock(self, obj):
        return obj.current_stock()


class InventorySerializer(serializers.ModelSerializer):
    """Serializer para Inventory."""
    
    product_name = serializers.CharField(source='product.name', read_only=True)
    product_sku = serializers.CharField(source='product.sku', read_only=True)
    
    class Meta:
        model = Inventory
        fields = '__all__'


class StockMovementSerializer(serializers.ModelSerializer):
    """Serializer para StockMovement."""
    
    product_name = serializers.CharField(source='product.name', read_only=True)
    created_by_name = serializers.CharField(source='created_by.get_full_name', read_only=True)
    
    class Meta:
        model = StockMovement
        fields = '__all__'


class OrderItemSerializer(serializers.ModelSerializer):
    """Serializer para OrderItem."""
    
    product_name = serializers.CharField(source='product.name', read_only=True)
    product_sku = serializers.CharField(source='product.sku', read_only=True)
    
    class Meta:
        model = OrderItem
        fields = '__all__'


class OrderSerializer(serializers.ModelSerializer):
    """Serializer para Order."""
    
    items = OrderItemSerializer(many=True, read_only=True)
    customer_name = serializers.CharField(source='customer.name', read_only=True)
    seller_name = serializers.CharField(source='seller.get_full_name', read_only=True)
    
    class Meta:
        model = Order
        fields = '__all__'
        read_only_fields = ['order_number', 'seller']


class OrderCreateSerializer(serializers.ModelSerializer):
    """Serializer para criar pedidos."""
    
    items = OrderItemSerializer(many=True)
    
    class Meta:
        model = Order
        fields = ['customer', 'discount', 'notes', 'items']
    
    def create(self, validated_data):
        items_data = validated_data.pop('items')
        order = Order.objects.create(**validated_data)
        
        for item_data in items_data:
            OrderItem.objects.create(order=order, **item_data)
        
        order.calculate_total()
        return order


class PaymentSerializer(serializers.ModelSerializer):
    """Serializer para Payment."""
    
    class Meta:
        model = Payment
        fields = '__all__'


class InvoiceSerializer(serializers.ModelSerializer):
    """Serializer para Invoice."""
    
    payments = PaymentSerializer(many=True, read_only=True)
    order_number = serializers.CharField(source='order.order_number', read_only=True)
    customer_name = serializers.CharField(source='order.customer.name', read_only=True)
    total_amount = serializers.SerializerMethodField()
    paid_amount = serializers.SerializerMethodField()
    remaining_amount = serializers.SerializerMethodField()
    
    class Meta:
        model = Invoice
        fields = '__all__'
        read_only_fields = ['invoice_number']
    
    def get_total_amount(self, obj):
        return obj.total_amount()
    
    def get_paid_amount(self, obj):
        return obj.paid_amount()
    
    def get_remaining_amount(self, obj):
        return obj.remaining_amount()



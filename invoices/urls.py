"""
URLs para invoices app.
"""
from django.urls import path
from . import views

urlpatterns = [
    path('', views.invoice_list, name='invoice_list'),
    path('<int:pk>/', views.invoice_detail, name='invoice_detail'),
    path('create/<int:order_pk>/', views.invoice_create, name='invoice_create'),
    path('<int:pk>/cancel/', views.invoice_cancel, name='invoice_cancel'),
]



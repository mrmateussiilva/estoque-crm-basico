"""
URLs para inventory app.
"""
from django.urls import path
from . import views

urlpatterns = [
    path('', views.inventory_list, name='inventory_list'),
    path('<int:pk>/', views.inventory_detail, name='inventory_detail'),
    path('<int:pk>/adjust/', views.stock_adjustment, name='stock_adjustment'),
    path('movements/', views.stock_movements, name='stock_movements'),
    path('alerts/', views.stock_alerts, name='stock_alerts'),
]



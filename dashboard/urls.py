from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard_home, name='dashboard'),
    path('low-stock/', views.low_stock_products, name='low_stock'),
]
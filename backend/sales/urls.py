from django.urls import path

from .views import SaleListView, sales_summary

urlpatterns = [
    path('sales/', SaleListView.as_view(), name='sale-list'),
    path('sales/summary/', sales_summary, name='sales-summary'),
]

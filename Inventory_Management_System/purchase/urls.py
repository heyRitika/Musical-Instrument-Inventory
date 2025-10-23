from django.urls import path
from . import views

urlpatterns = [
    path('', views.purchase_list, name='purchase_list'),
    path('add/', views.add_purchase, name='add_purchase'),
    path('delete/<int:id>/', views.delete_purchase, name='delete_purchase'),
    # 2. Add Stock view (to fix the NoReverseMatch error)
    path('add/', views.add_stock, name='add_stock'),
]
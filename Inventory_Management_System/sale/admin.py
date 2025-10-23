# sale/admin.py
from django.contrib import admin
from .models import Sale, SaleItem, Cart, CartItem

@admin.register(Sale)
class SaleAdmin(admin.ModelAdmin):
    list_display = ('id', 'customer_name', 'total_amount', 'status', 'sale_date')
    list_filter = ('status', 'sale_date')
    search_fields = ('customer_name', 'customer_email')
    date_hierarchy = 'sale_date'

@admin.register(SaleItem)
class SaleItemAdmin(admin.ModelAdmin):
    list_display = ('sale', 'product', 'quantity', 'price', 'subtotal')
    list_filter = ('sale__sale_date',)
    search_fields = ('product__name', 'sale__customer_name')

@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ('id', 'session_key', 'created_at')
    search_fields = ('session_key',)

@admin.register(CartItem)
class CartItemAdmin(admin.ModelAdmin):
    list_display = ('cart', 'product', 'quantity', 'added_at')
    search_fields = ('product__name',)
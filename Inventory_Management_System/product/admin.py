from django.contrib import admin
from .models import Product

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'company', 'price', 'stock')
    list_filter = ('company',)
    search_fields = ('name', 'company__name')
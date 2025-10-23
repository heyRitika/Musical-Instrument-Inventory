# purchase/admin.py

from django.contrib import admin
from .models import Purchase

class PurchaseAdmin(admin.ModelAdmin):
    # CORRECTED list_display: using existing model fields
    list_display = ('product', 'quantity', 'supplier', 'purchase_date')
    
    # Optional Admin features for better navigation
    list_filter = ('purchase_date', 'supplier')
    search_fields = ('product__name', 'supplier')
    date_hierarchy = 'purchase_date'

# Register the model with the customized admin class
admin.site.register(Purchase, PurchaseAdmin)
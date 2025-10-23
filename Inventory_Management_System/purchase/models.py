# purchase/models.py (Snippet - Focus on the save method)

from django.db import models
from product.models import Product

class Purchase(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()
    purchase_date = models.DateTimeField(auto_now_add=True)
    supplier = models.CharField(max_length=150, blank=True)

    def __str__(self):
        return f"Purchase {self.product.name} x{self.quantity}"

    def save(self, *args, **kwargs):
        is_new = self._state.adding
        super().save(*args, **kwargs)
        # If new purchase, increase product stock
        if is_new:
            p = self.product
            # CRITICAL CORRECTION: Use 'stock' instead of 'stock_quantity'
            p.stock += self.quantity 
            p.save()
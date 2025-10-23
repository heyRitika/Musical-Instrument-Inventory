from django.db import models
from company.models import Company

class Product(models.Model):
    name = models.CharField(max_length=100)
    product_image=models.ImageField(upload_to='product_images/', blank=True, null=True)
    company = models.ForeignKey(Company, on_delete=models.CASCADE, verbose_name="Related Instrument")
    price = models.FloatField()
    stock = models.IntegerField(default=0) # Standardized stock field

    def __str__(self):
        return self.name
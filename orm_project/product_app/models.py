from django.db import models

# Create your models here.
class Product(models.Model):
    product_name=models.CharField(max_length=200)
    ram=models.CharField(max_length=50)
    battery=models.CharField(max_length=100)
    processor=models.CharField(max_length=200)
    supplier=models.CharField(max_length=100)
    price=models.DecimalField(max_digits=10,decimal_places=2)
    
    
    def __str__(self):
        return self.product_name
    

from django.db import models


class Product(models.Model):
    CATEGORY_CHOICES = [
        ('Phone',  'Telefon'),
        ('Laptop',  'Noutbuk'),
        ('Audio',  'Ses Sistemleri'),
    ]

    name = models.CharField(max_length=200)
    brand = models.CharField(max_length=100)
    category = models.CharField(max_length=50,  choices=CATEGORY_CHOICES)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField(null=True, blank=True)
    in_stock = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name
    
    
from django.db import models

# Create your models here.
from django.db import models

class Registration(models.Model):
    email = models.EmailField(max_length=40, primary_key=True)
    username = models.CharField(max_length=40)    
    password = models.CharField(max_length=200)

    def __str__(self):
        return self.username

class Product(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='products/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name    
from django.db import models

# Create your models here.


class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Product(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    name = models.CharField(max_length=200)       
    price = models.DecimalField(max_digits=10, decimal_places=2) 
    description = models.TextField(blank=True)     

    def __str__(self):
        return self.name

class Review(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    author = models.CharField(max_length=100)      
    text = models.TextField()                      
    created_at = models.DateTimeField(auto_now_add=True) 

    def __str__(self):
        return f"{self.author} - {self.product.name}"  
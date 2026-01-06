from django.db import models

# Create your models here.


class Category(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name
    

class Product(models.Model):
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE
    )
    name = models.CharField(max_length=150)
    price = models.IntegerField()
    description = models.TextField(max_length=500)
    image = models.ImageField(upload_to='products/')

    def __str__(self):
        return self.name
    
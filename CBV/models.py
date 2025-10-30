from django.db import models



class Category(models.Model):
    name = models.CharField(max_length=64)

# Create your models here.
class Product(models.Model):
    name = models.CharField(max_length=127, null=True)
    price = models.IntegerField(null=True)
    image = models.ImageField(null=True, blank=True)
    category = models.ForeignKey(Category ,on_delete=models.CASCADE)
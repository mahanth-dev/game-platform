from django.db import models


class Product(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)


class Package(models.Model):
    product = models.ForeignKey(Product, related_name='packages', on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    price = models.IntegerField()
    duration = models.IntegerField()


# ATTACH MANAGER WITHOUT CIRCULAR IMPORT
from .manager import ProductManager
Product.add_to_class('objects', ProductManager())

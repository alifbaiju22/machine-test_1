from django.db import models

# Create your models here.
class Category(models.Model):
    vegeterian=models.CharField(max_length=200)
    non_veg=models.CharField(max_length=200)
    
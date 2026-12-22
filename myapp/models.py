from django.db import models

# Create your models here.
class Category(models.Model):
    vegeterian=models.CharField(max_length=200)
    non_veg=models.CharField(max_length=200)

class Food(models.Model):
    food_name=models.CharField(max_length=200)
    food_price=models.IntegerField()
    image = models.ImageField(upload_to="food_images/", blank=True)
    category=models.ForeignKey(Category,on_delete=models.CASCADE)

from rest_framework import serializers
from .models import Category,Food

class FoodSerializer(serializers.ModelSerializer):
    class Meta:
        model=Food
        fields=["food_name","food_price"]

class CategorySerializer(serializers.ModelSerializer):
    class meta:
        model=Category
        fields=["vegeterian","non_veg"]
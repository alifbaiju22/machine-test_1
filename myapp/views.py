from django.shortcuts import render
from .serializers import FoodSerializer
from .models import Category,Food
from rest_framework.response import Response
from rest_framework.decorators import api_view

# Create your views here.

@api_view(['POST'])
def add_food(request):
    print(request.data)
    FoodSerializer_obj=FoodSerializer(data=request.data)
    print (FoodSerializer_obj.is_valid())
    if FoodSerializer_obj.is_valid():
        FoodSerializer_obj.save()
        return Response({"Food is saved"})
    return Response(FoodSerializer_obj.errors)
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


@api_view(['GET'])
def all_foods(request):
    Food_data=Food.objects.all()
    FoodSerializer_obj=FoodSerializer(Food_data,many=True)
    Food_json_data=FoodSerializer_obj.data
    return Response(Food_json_data)

@api_view(['GET'])
def single_food(request,id):
    Food_data=Food.objects.get(id=id)
    FoodSerializer_obj=FoodSerializer(Food_data,many=False)
    Food_json_data=FoodSerializer_obj.data
    return Response(Food_json_data)


@api_view(['DELETE'])
def delete_food(request,id):
    Food_data=Food.objects.get(id=id)
    
from django.shortcuts import render
from django.db.models import Q
from .models import Category ,Product
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .models import Product, Category
from .serializers import ProductSerializer, CategorySerializer

@api_view(["GET"])
def index(request):

    products = Product.objects.all().order_by('?')
    categories = Category.objects.all()

    product_data = ProductSerializer(products, many=True).data
    category_data = CategorySerializer(categories, many=True).data

    return Response({
        "products": product_data,
        "categories": category_data
    })

def home(request):
    context = {}
    return render(request,'products/index.html',context)

from rest_framework import serializers
from .models import Product, Category


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["id", "name", "description"]


class ProductSerializer(serializers.ModelSerializer):
    category = serializers.CharField(source="category.name")

    class Meta:
        model = Product
        fields = [
            "id",
            "name",
            "description",
            "image",
            "category",
            "price",
            "food_day",
            "nopeople1",
            "nopeople2",
            "nopeople3",
            "nopeople4",
            "nopeople5_6",
            "nopeople7_8",
        ]
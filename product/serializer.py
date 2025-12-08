from rest_framework import serializers
from .models import Product, Package


class PackageSerializer(serializers.ModelSerializer):
    class Meta:
        model = Package
        fields = ['id', 'name', 'price', 'duration']


class ProductListSerializer(serializers.ModelSerializer):
    min_price = serializers.DecimalField(max_digits=12, decimal_places=2)

    class Meta:
        model = Product
        fields = ['id', 'name', 'min_price']


class ProductDetailSerializer(serializers.ModelSerializer):
    packages = PackageSerializer(many=True)

    class Meta:
        model = Product
        fields = ['id', 'name', 'description', 'packages']
